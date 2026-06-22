import cv2
import os
import numpy as np

def detect_faces(image_path):
    """
    检测图像中的人脸
    """
    # 加载图像
    image = cv2.imread(image_path)
    if image is None:
        print(f"无法加载图像: {image_path}")
        return None, None
    
    # 转换为灰度图
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # 加载人脸检测器
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    # 检测人脸
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30),
        flags=cv2.CASCADE_SCALE_IMAGE
    )
    
    return image, faces

def preprocess_face_for_recognition(face_img):
    """
    预处理用于识别的人脸图像，与训练时使用相同的预处理
    """
    # 确保图像是灰度图
    if len(face_img.shape) == 3:
        gray = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    else:
        gray = face_img.copy()
    
    # 应用与训练相同的预处理步骤
    # 1. 直方图均衡化 - 提高对比度
    equalized = cv2.equalizeHist(gray)
    
    # 2. 高斯模糊 - 减少噪声
    blurred = cv2.GaussianBlur(equalized, (3, 3), 0)
    
    # 3. 使用CLAHE (对比度限制自适应直方图均衡化)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(blurred)
    
    # 4. 标准化尺寸
    normalized = cv2.resize(enhanced, (100, 100))
    
    return normalized

def recognize_face_in_image(image_path, face_recognizer, labels_dict):
    """
    在图像中识别人脸
    """
    # 检测人脸
    image, faces = detect_faces(image_path)
    
    if image is None or faces is None:
        return None
    
    # 加载标签字典的反向映射
    id_to_name = {v: k for k, v in labels_dict.items()}
    
    # 预加载人脸检测器，避免在循环中重复创建
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    for (x, y, w, h) in faces:
        # 提取人脸区域
        face_roi = cv2.cvtColor(image[y:y+h, x:x+w], cv2.COLOR_BGR2GRAY)
        
        # 预处理人脸图像以匹配训练时的处理方式
        processed_face = preprocess_face_for_recognition(face_roi)
        
        # 进行人脸识别
        try:
            label, confidence = face_recognizer.predict(processed_face)
            name = id_to_name.get(label, "未知")
            # 调整置信度计算方式，使用更合理的公式
            confidence_percent = max(0, 100 - int(confidence))
            
            # 在图像上绘制矩形和标签
            cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(image, f"{name} ({confidence_percent}%)", 
                       (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        except cv2.error as e:
            # 如果识别失败，至少绘制人脸框
            print(f"人脸识别错误: {str(e)}")
            cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(image, "未知", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        except Exception as e:
            print(f"未知错误: {str(e)}")
            cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(image, "未知", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    
    return image

def load_trained_model():
    """
    加载训练好的人脸识别模型
    """
    model_path = os.path.join(os.path.dirname(__file__), 'models', 'face_recognizer.yml')
    
    if not os.path.exists(model_path):
        print("未找到训练好的模型文件，将使用人脸检测功能")
        return None, {}
    
    # 检查 cv2.face 模块是否存在
    if not hasattr(cv2, 'face'):
        print("警告: cv2 模块中没有 'face' 属性")
        print("人脸识别功能不可用，仅进行人脸检测")
        print("如需人脸识别，请安装 opencv-contrib-python: pip install opencv-contrib-python")
        return None, {}
    
    try:
        # 创建LBPH人脸识别器
        face_recognizer = cv2.face.LBPHFaceRecognizer_create()
        face_recognizer.read(model_path)
        print("成功加载训练好的人脸识别模型")
    except cv2.error as e:
        print(f"加载模型文件时出错: {str(e)}")
        print("可能需要重新训练模型")
        return None, {}
    except Exception as e:
        print(f"未知错误: {str(e)}")
        return None, {}
    
    # 加载标签字典
    labels_path = os.path.join(os.path.dirname(__file__), 'models', 'labels_dict.npy')
    labels_dict = {}
    if os.path.exists(labels_path):
        try:
            labels_dict = np.load(labels_path, allow_pickle=True).item()
            print(f"成功加载标签字典，包含 {len(labels_dict)} 个标签")
        except Exception as e:
            print(f"加载标签字典时出错: {str(e)}")
            labels_dict = {}
    else:
        print("未找到标签字典文件")
    
    return face_recognizer, labels_dict

def main():
    """
    主函数 - 实时人脸识别，具有更强的容错性
    """
    # 加载训练好的模型
    face_recognizer, labels_dict = load_trained_model()
    
    # 如果无法加载模型，仍然可以进行人脸检测
    if face_recognizer is None:
        print("未加载识别模型，仅进行人脸检测")
    
    # 尝试打开摄像头，如果失败则尝试其他索引
    cap = None
    for i in range(3):  # 尝试最多3个摄像头索引
        try:
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                ret, test_frame = cap.read()
                if ret:
                    print(f"成功打开摄像头 {i}")
                    break
                else:
                    cap.release()
        except:
            continue
    
    if cap is None or not cap.isOpened():
        print("无法打开任何摄像头")
        return
    
    # 设置摄像头参数，带错误处理
    try:
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cap.set(cv2.CAP_PROP_FPS, 30)
    except:
        print("无法设置摄像头参数，使用默认参数")
    
    print("开始人脸识别，按 'q' 键退出")
    
    # 预加载人脸检测器，避免在循环中重复创建
    try:
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    except Exception as e:
        print(f"无法加载人脸检测器: {e}")
        cap.release()
        return
    
    # 性能统计
    frame_count = 0
    import time
    start_time = time.time()
    
    # 添加一个计数器来跟踪连续的摄像头错误
    consecutive_errors = 0
    max_consecutive_errors = 10
    
    while True:
        try:
            ret, frame = cap.read()
            
            if not ret:
                print("无法接收摄像头数据，尝试重新连接...")
                consecutive_errors += 1
                if consecutive_errors >= max_consecutive_errors:
                    print("连续多次无法接收摄像头数据，退出...")
                    break
                # 短暂休眠后继续
                time.sleep(0.1)
                continue
            else:
                consecutive_errors = 0  # 重置错误计数
            
            # 转换为灰度图
            try:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            except:
                print("转换灰度图失败")
                continue
            
            # 检测人脸 - 使用多种参数设置以提高检测率
            faces = []
            # 尝试多个参数组合
            for scale in [1.05, 1.1, 1.2]:
                for neighbors in [3, 4, 5]:
                    faces = face_cascade.detectMultiScale(
                        gray,
                        scaleFactor=scale,
                        minNeighbors=neighbors,
                        minSize=(30, 30),
                        flags=cv2.CASCADE_SCALE_IMAGE
                    )
                    if len(faces) > 0:
                        break
                if len(faces) > 0:
                    break
            
            # 如果有训练好的模型，进行人脸识别
            if face_recognizer is not None:
                # 对检测到的每个人脸进行识别
                for (x, y, w, h) in faces:
                    try:
                        face_roi = gray[y:y+h, x:x+w]
                        
                        # 预处理人脸图像以匹配训练时的处理方式
                        processed_face = preprocess_face_for_recognition(face_roi)
                        
                        label, confidence = face_recognizer.predict(processed_face)
                        name = labels_dict.get(label, "未知")
                        # 调整置信度计算方式，使用更合理的公式
                        confidence_percent = max(0, 100 - int(confidence))
                        
                        # 根据置信度设置颜色（置信度高为绿色，低为红色）
                        color = (0, 255, 0) if confidence_percent > 60 else (0, 0, 255)
                        
                        # 在图像上绘制矩形和标签
                        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
                        cv2.putText(frame, f"{name} ({confidence_percent}%)", 
                                   (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
                    except cv2.error as e:
                        print(f"人脸识别错误: {str(e)}")
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
                        cv2.putText(frame, "未知", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                    except Exception as e:
                        print(f"未知识别错误: {str(e)}")
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
                        cv2.putText(frame, "未知", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            else:
                # 仅进行人脸检测
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    cv2.putText(frame, "人脸", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
            
            # 显示帧率
            frame_count += 1
            elapsed_time = time.time() - start_time
            if elapsed_time > 0:
                fps = frame_count / elapsed_time
                cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # 显示结果
            cv2.imshow('人脸识别', frame)
            
            # 按 'q' 键退出
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
        except KeyboardInterrupt:
            print("\n用户中断程序")
            break
        except Exception as e:
            print(f"处理帧时发生错误: {e}")
            continue
    
    # 释放资源
    try:
        cap.release()
    except:
        pass
    cv2.destroyAllWindows()
    
    # 输出性能统计
    total_time = time.time() - start_time
    avg_fps = frame_count / total_time if total_time > 0 else 0
    print(f"识别结束，总帧数: {frame_count}, 总时间: {total_time:.2f}秒, 平均FPS: {avg_fps:.2f}")

if __name__ == "__main__":
    main()