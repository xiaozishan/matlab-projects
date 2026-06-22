import cv2
import os
import numpy as np

def preprocess_face_image(face_img):
    """
    预处理人脸图像以提高训练质量
    :param face_img: 输入的人脸图像
    :return: 预处理后的人脸图像
    """
    # 确保图像是灰度图
    if len(face_img.shape) == 3:
        gray = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    else:
        gray = face_img.copy()
    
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

def assess_face_quality(face_img):
    """
    评估人脸图像质量
    :param face_img: 人脸图像
    :return: 质量分数 (0-100)
    """
    # 转换为灰度图（如果需要）
    if len(face_img.shape) == 3:
        gray_face = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    else:
        gray_face = face_img
    
    # 1. 清晰度评估 (拉普拉斯方差)
    laplacian_var = cv2.Laplacian(gray_face, cv2.CV_64F).var()
    sharpness_score = min(100, laplacian_var / 100.0)  # 标准化到0-100
    
    # 2. 亮度评估
    mean_brightness = np.mean(gray_face)
    brightness_score = 100 - abs(mean_brightness - 128) / 1.28  # 理想亮度约128
    
    # 3. 对比度评估
    contrast_score = np.std(gray_face) / 2.55  # 标准化到0-100
    
    # 4. 尺寸评估 (人脸大小是否合适)
    height, width = gray_face.shape
    size_score = min(100, max(0, (min(height, width) - 50) / 5.0))  # 至少50x50像素
    
    # 综合评分 (加权平均)
    total_score = (sharpness_score * 0.4 + brightness_score * 0.2 + 
                   contrast_score * 0.2 + size_score * 0.2)
    
    return max(0, min(100, total_score))

def capture_faces_for_training(person_name, num_images=20, save_dir='datasets', quality_threshold=40):
    """
    采集人脸数据用于训练，带有更强的容错机制
    :param person_name: 人员姓名
    :param num_images: 采集图像数量
    :param save_dir: 保存目录
    :param quality_threshold: 图像质量阈值 (0-100) - 降低默认值以提高采集成功率
    """
    # 创建保存目录
    person_dir = os.path.join(save_dir, person_name)
    if not os.path.exists(person_dir):
        try:
            os.makedirs(person_dir, exist_ok=True)
        except OSError:
            print(f"无法创建目录: {person_dir}")
            return
    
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
    
    # 加载人脸检测器
    try:
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    except:
        print("无法加载人脸检测器")
        cap.release()
        return
    
    print(f"开始采集 {person_name} 的人脸数据，总共需要 {num_images} 张图片")
    print(f"质量阈值: {quality_threshold} (较低的值会提高采集成功率)")
    print("请在摄像头前调整位置，确保人脸清晰可见")
    print("按 'c' 键采集图像，按 'q' 键退出")
    
    count = 0
    consecutive_failures = 0  # 连续失败次数，用于提示用户
    frame_skip = 0  # 跳帧计数器，减少CPU使用
    max_consecutive_failures = 15  # 最大连续失败次数
    
    while count < num_images:
        ret, frame = cap.read()
        if not ret:
            print("无法接收摄像头数据，尝试重新连接...")
            # 尝试重新连接摄像头
            cap.release()
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                print("重新连接摄像头失败")
                break
            continue
        
        frame_skip += 1
        # 每3帧处理1帧以减少CPU使用
        if frame_skip % 3 != 0:
            cv2.imshow('Face Capture for Training', frame)
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            continue
        
        # 转换为灰度图进行人脸检测
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # 检测人脸 - 使用多种参数设置以提高检测率
        faces = []
        # 尝试多个参数组合
        for scale in [1.05, 1.1, 1.2]:
            for neighbors in [3, 4, 5]:
                faces = face_cascade.detectMultiScale(
                    gray,
                    scaleFactor=scale,
                    minNeighbors=neighbors,
                    minSize=(40, 40),
                    maxSize=(400, 400)
                )
                if len(faces) > 0:
                    break
            if len(faces) > 0:
                break
        
        # 显示提示信息
        cv2.putText(frame, f"Capturing for {person_name}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f"Captured: {count}/{num_images}", (10, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # 绘制人脸框和质量指示
        for (x, y, w, h) in faces:
            # 提取人脸区域
            face_roi = frame[y:y+h, x:x+w]
            
            # 评估人脸质量
            quality_score = assess_face_quality(face_roi)
            
            # 根据质量设置颜色
            if quality_score >= quality_threshold:
                color = (0, 255, 0)  # 高质量 - 绿色
                quality_text = f"Good ({quality_score:.1f})"
            elif quality_score >= quality_threshold * 0.7:
                color = (0, 255, 255)  # 中等质量 - 黄色
                quality_text = f"OK ({quality_score:.1f})"
            else:
                color = (0, 0, 255)  # 低质量 - 红色
                quality_text = f"Low ({quality_score:.1f})"
            
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            # 在人脸框上显示质量评分
            cv2.putText(frame, quality_text, (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        
        # 显示质量阈值提示
        cv2.putText(frame, f"Quality threshold: {quality_threshold}", (10, 90), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # 显示预览
        cv2.imshow('Face Capture for Training', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):
            # 如果检测到人脸，尝试保存图像
            if len(faces) > 0:
                # 选择最大质量的人脸
                best_face_idx = 0
                best_quality = 0
                for i, (x, y, w, h) in enumerate(faces):
                    face_roi = frame[y:y+h, x:x+w]
                    quality_score = assess_face_quality(face_roi)
                    if quality_score > best_quality:
                        best_quality = quality_score
                        best_face_idx = i
                
                # 检查最佳人脸质量
                x, y, w, h = faces[best_face_idx]
                best_face_roi = frame[y:y+h, x:x+w]
                
                # 即使质量分数低于阈值也保存，但要标记
                # 预处理人脸图像
                processed_face = preprocess_face_image(best_face_roi)
                
                # 保存原始彩色图像
                img_filename = os.path.join(person_dir, f"{person_name}_{count+1:02d}_{int(best_quality)}_Q{1 if best_quality >= quality_threshold else 0}.jpg")
                try:
                    cv2.imwrite(img_filename, frame)
                except Exception as e:
                    print(f"保存图像失败: {e}")
                    continue
                
                # 保存预处理后的人脸区域
                face_filename = os.path.join(person_dir, f"{person_name}_face_{count+1:02d}_{int(best_quality)}_Q{1 if best_quality >= quality_threshold else 0}.jpg")
                try:
                    cv2.imwrite(face_filename, processed_face)
                except Exception as e:
                    print(f"保存人脸图像失败: {e}")
                    continue
                
                print(f"已保存图像 (质量分数: {best_quality:.1f}, {'高质量' if best_quality >= quality_threshold else '一般质量'}): {face_filename}")
                count += 1
                consecutive_failures = 0  # 重置连续失败计数
            else:
                print("未检测到人脸，请调整位置")
                consecutive_failures += 1
        
        elif key == ord('q'):
            break
        
        # 如果连续多次失败，给出提示
        if consecutive_failures >= max_consecutive_failures:
            print(f"提示：连续 {max_consecutive_failures} 次未检测到人脸，请检查:")
            print("- 摄像头前是否有人脸")
            print("- 光线是否充足")
            print("- 是否离摄像头太近或太远")
            print("- 摄像头是否被遮挡")
            # 给用户一些时间来解决这些问题
            for i in range(5, 0, -1):
                print(f"继续等待... {i}秒后继续", end='\r')
                import time
                time.sleep(1)
            print()  # 换行
            consecutive_failures = 0  # 重置计数
    
    # 释放资源
    try:
        cap.release()
    except:
        pass
    cv2.destroyAllWindows()
    
    print(f"采集完成！共保存了 {count} 张图像到 {person_dir}")
    
    if count < num_images:
        print(f"警告：只采集了 {count}/{num_images} 张图像")
        print(f"建议：您可以再次运行此程序为 {person_name} 采集更多图像以提高识别准确性")


def capture_multiple_people():
    """
    为多个人采集人脸数据
    """
    print("人脸识别数据采集程序")
    print("=" * 40)
    
    while True:
        person_name = input("请输入人员姓名 (输入 'quit' 退出): ").strip()
        if person_name.lower() == 'quit':
            break
        
        if not person_name:
            print("姓名不能为空，请重新输入")
            continue
        
        try:
            num_images = int(input(f"请输入要采集的图像数量 (默认20): ") or "20")
        except ValueError:
            num_images = 20
            print("输入无效，使用默认值20")
        
        print(f"\n即将为 {person_name} 采集 {num_images} 张图像")
        print("准备就绪后按 Enter 键开始...")
        input()
        
        capture_faces_for_training(person_name, num_images)
        print("\n" + "="*40)


def detect_face_landmarks(face_img):
    """
    使用OpenCV的内置人脸检测器检测面部特征点
    注意：这里使用简化方法，实际项目中可以使用更高级的库如dlib
    """
    gray = face_img if len(face_img.shape) == 2 else cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    
    # 加载眼睛检测器用于简单的人脸对齐
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
    
    # 检测眼睛
    eyes = eye_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    
    if len(eyes) >= 2:
        # 假设检测到两只眼睛，计算它们的位置
        eye_centers = []
        for (ex, ey, ew, eh) in eyes:
            eye_centers.append((ex + ew//2, ey + eh//2))
        
        if len(eye_centers) >= 2:
            # 使用两只眼睛的中心点来对齐人脸
            left_eye = eye_centers[0] if eye_centers[0][0] < eye_centers[1][0] else eye_centers[1]
            right_eye = eye_centers[1] if eye_centers[0][0] < eye_centers[1][0] else eye_centers[0]
            
            # 计算旋转角度
            dy = right_eye[1] - left_eye[1]
            dx = right_eye[0] - left_eye[0]
            angle = np.degrees(np.arctan2(dy, dx))
            
            return angle, left_eye, right_eye
    
    # 如果检测不到眼睛，返回默认值
    return 0, (face_img.shape[1]//4, face_img.shape[0]//3), (3*face_img.shape[1]//4, face_img.shape[0]//3)

def align_face(face_img):
    """
    对齐人脸图像
    """
    gray = face_img if len(face_img.shape) == 2 else cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    
    # 检测旋转角度
    angle, left_eye, right_eye = detect_face_landmarks(face_img)
    
    # 如果角度差异较大，进行旋转校正
    if abs(angle) > 5:  # 阈值可调整
        # 创建旋转矩阵
        center = ((left_eye[0] + right_eye[0]) // 2, (left_eye[1] + right_eye[1]) // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        
        # 旋转图像
        aligned_face = cv2.warpAffine(gray, M, (gray.shape[1], gray.shape[0]), flags=cv2.INTER_CUBIC)
        return aligned_face
    
    return gray

def enhance_training_data(image_path, output_dir):
    """
    通过数据增强增加训练样本
    :param image_path: 原始图像路径
    :param output_dir: 输出目录
    """
    img = cv2.imread(image_path)
    if img is None:
        print(f"无法加载图像: {image_path}")
        return
    
    # 转换为灰度图
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 检测人脸
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)
    
    if len(faces) > 0:
        (x, y, w, h) = faces[0]
        face = gray[y:y+h, x:x+w]
        
        # 对齐人脸
        aligned_face = align_face(face)
        
        # 调整大小以便处理
        face = cv2.resize(aligned_face, (100, 100))
        
        # 生成数据增强变体
        variations = [face]  # 原图
        
        # 旋转变化
        for angle in [-15, -10, 10, 15]:
            M = cv2.getRotationMatrix2D((50, 50), angle, 1)
            rotated = cv2.warpAffine(face, M, (100, 100), flags=cv2.INTER_LINEAR)
            variations.append(rotated)
        
        # 亮度变化
        for beta in [-40, -20, 20, 40]:
            bright = cv2.convertScaleAbs(face, alpha=1, beta=beta)
            variations.append(bright)
        
        # 对比度变化
        for alpha in [0.8, 1.2]:
            contrast = cv2.convertScaleAbs(face, alpha=alpha, beta=0)
            variations.append(contrast)
        
        # 添加噪声
        for noise_level in [5, 15]:
            noise = np.random.normal(0, noise_level, face.shape).astype(np.uint8)
            noisy = cv2.add(face, noise)
            variations.append(noisy)
        
        # 模糊处理
        for blur_size in [3, 5]:
            blurred = cv2.GaussianBlur(face, (blur_size, blur_size), 0)
            variations.append(blurred)
        
        # 保存所有变体
        base_name = os.path.splitext(os.path.basename(image_path))[0]
        for i, var in enumerate(variations):
            output_path = os.path.join(output_dir, f"{base_name}_aug_{i+1:02d}.jpg")
            cv2.imwrite(output_path, var)
        
        print(f"为 {base_name} 生成了 {len(variations)} 个增强图像")


if __name__ == "__main__":
    # 询问用户使用哪种模式
    print("请选择模式:")
    print("1. 采集新的人脸数据")
    print("2. 数据增强现有图像")
    
    choice = input("请输入选择 (1 或 2): ").strip()
    
    if choice == "1":
        capture_multiple_people()
    elif choice == "2":
        image_path = input("请输入要增强的图像路径: ").strip()
        output_dir = input("请输入输出目录路径: ").strip()
        
        if os.path.exists(image_path) and os.path.isdir(output_dir):
            enhance_training_data(image_path, output_dir)
            print("数据增强完成")
        else:
            print("路径不存在或无效")
    else:
        print("无效选择")
