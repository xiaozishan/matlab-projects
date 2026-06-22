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

def prepare_training_data(data_folder_path):
    """
    准备训练数据，包含预处理和质量检查，具有更强的容错性
    """
    # 获取所有人员文件夹
    try:
        dirs = os.listdir(data_folder_path)
    except OSError:
        print(f"无法访问数据文件夹: {data_folder_path}")
        print("正在创建示例数据结构...")
        os.makedirs(os.path.join(data_folder_path, "示例人员"), exist_ok=True)
        print("请在 datasets/示例人员/ 目录下添加一些图像文件")
        return [], [], {}
    
    faces = []
    labels = []
    labels_dict = {}
    label_id = 0
    
    # 预加载人脸检测器，带重试机制
    face_cascade = None
    for attempt in range(3):
        try:
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            if face_cascade.empty():
                face_cascade = None
                continue
            break
        except:
            print(f"尝试加载人脸检测器... {attempt+1}/3")
            continue
    
    if face_cascade is None:
        print("无法加载人脸检测器，尝试备用方案...")
        # 创建一个简单的函数来模拟人脸检测（虽然效果会很差）
        def dummy_detect(img, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)):
            h, w = img.shape[:2]
            # 简单地返回图像中心区域作为"人脸"
            center_x, center_y = w // 2, h // 2
            face_w, face_h = min(w, h) // 2, min(w, h) // 2
            x, y = center_x - face_w // 2, center_y - face_h // 2
            return np.array([[x, y, face_w, face_h]])
    else:
        def dummy_detect(img, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)):
            return face_cascade.detectMultiScale(img, scaleFactor, minNeighbors, minSize)

    for dir_name in dirs:
        if not os.path.isdir(os.path.join(data_folder_path, dir_name)):
            continue
            
        # 将人名映射到标签ID
        labels_dict[dir_name] = label_id
        
        subject_dir_path = os.path.join(data_folder_path, dir_name)
        try:
            image_names = os.listdir(subject_dir_path)
        except OSError:
            print(f"无法访问目录: {subject_dir_path}")
            continue
        
        valid_images = 0
        failed_images = 0
        skipped_files = 0
        
        for image_name in image_names:
            # 检查文件扩展名
            if image_name.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.tiff')):
                continue  # 这是图像文件，需要处理
            elif image_name.startswith("."):
                continue  # 隐藏文件，跳过
            else:
                # 不是图像文件，跳过
                skipped_files += 1
                continue
            
            image_path = os.path.join(subject_dir_path, image_name)
            
            # 验证文件是否存在并可读
            if not os.access(image_path, os.R_OK):
                print(f"文件不可读: {image_path}")
                failed_images += 1
                continue
                
            # 检查文件大小
            try:
                file_size = os.path.getsize(image_path)
                if file_size < 1024:  # 小于1KB
                    print(f"图像文件过小，可能已损坏: {image_path}")
                    skipped_files += 1
                    continue
                if file_size > 20 * 1024 * 1024:  # 大于20MB
                    print(f"图像文件过大: {image_path}")
                    skipped_files += 1
                    continue
            except OSError:
                print(f"无法获取文件大小: {image_path}")
                failed_images += 1
                continue
            
            # 读取图像 - 带异常处理
            image = None
            try:
                image = cv2.imread(image_path)
            except:
                print(f"OpenCV无法读取图像: {image_path}")
            
            if image is None:
                # 尝试使用Pillow库作为备选
                try:
                    from PIL import Image
                    import numpy as np
                    pil_img = Image.open(image_path)
                    # 转换为numpy数组 (RGB -> BGR)
                    image = np.array(pil_img)
                    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
                except:
                    print(f"无法读取图像 (备选方法也失败): {image_path}")
                    failed_images += 1
                    continue
            
            if image is None:
                print(f"无法读取图像: {image_path}")
                failed_images += 1
                continue
                
            # 检查图像尺寸是否合理
            height, width = image.shape[:2]
            if height < 20 or width < 20:
                print(f"图像尺寸太小: {image_path} ({width}x{height})")
                skipped_files += 1
                continue
            if height > 4000 or width > 4000:
                print(f"图像尺寸太大: {image_path} ({width}x{height})")
                skipped_files += 1
                continue
                
            # 转换为灰度图
            try:
                if len(image.shape) == 3:
                    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                else:
                    gray = image
            except:
                print(f"转换灰度图失败: {image_path}")
                failed_images += 1
                continue
            
            # 检测人脸 - 尝试多种参数设置
            faces_rect = []
            # 尝试多个参数组合
            for scale in [1.05, 1.1, 1.2, 1.3]:
                for neighbors in [3, 4, 5, 6]:
                    for min_size in [(20, 20), (30, 30), (40, 40)]:
                        try:
                            if face_cascade is not None:
                                faces_rect = face_cascade.detectMultiScale(
                                    gray,
                                    scaleFactor=scale,
                                    minNeighbors=neighbors,
                                    minSize=min_size
                                )
                            else:
                                faces_rect = dummy_detect(gray, scale, neighbors, min_size)
                            
                            if len(faces_rect) > 0:
                                break
                        except:
                            continue
                    if len(faces_rect) > 0:
                        break
                if len(faces_rect) > 0:
                    break
            
            if len(faces_rect) > 0:
                # 取最大面积的人脸
                selected_face = faces_rect[0]
                if len(faces_rect) > 1:
                    areas = [w*h for (x, y, w, h) in faces_rect]
                    max_area_idx = areas.index(max(areas))
                    selected_face = faces_rect[max_area_idx]
                
                # 确保人脸区域在图像范围内
                x, y, w, h = selected_face
                x, y, w, h = max(0, x), max(0, y), min(w, gray.shape[1]-x), min(h, gray.shape[0]-y)
                
                if w > 10 and h > 10:  # 确保人脸区域不为0
                    face = gray[y:y+h, x:x+w]
                    
                    # 评估人脸质量 (带异常处理)
                    quality_score = 0
                    try:
                        quality_score = assess_face_quality(face)
                    except:
                        print(f"质量评估失败，使用默认值: {image_path}")
                        quality_score = 50  # 默认中等质量
                    
                    # 即使质量分数较低也尝试使用，但记录
                    try:
                        aligned_face = align_face(face)
                        processed_face = preprocess_face_image(aligned_face)
                        
                        if processed_face is not None and processed_face.size > 0:
                            faces.append(processed_face)
                            labels.append(label_id)
                            valid_images += 1
                        else:
                            print(f"预处理后图像无效: {image_path}")
                            failed_images += 1
                    except Exception as e:
                        print(f"预处理图像时出错: {image_path}, 错误: {e}")
                        failed_images += 1
                        # 作为最后备选，使用原始人脸区域
                        try:
                            processed_face = preprocess_face_image(face)
                            if processed_face is not None and processed_face.size > 0:
                                faces.append(processed_face)
                                labels.append(label_id)
                                valid_images += 1
                        except:
                            print(f"备选预处理也失败: {image_path}")
                else:
                    print(f"人脸区域太小: {image_path}")
                    skipped_files += 1
            else:
                print(f"在图像中未检测到人脸: {image_path}")
                # 尝试使用更宽松的参数
                for scale in [1.03, 1.4, 1.5]:
                    for neighbors in [2, 3]:
                        try:
                            if face_cascade is not None:
                                faces_rect = face_cascade.detectMultiScale(
                                    gray,
                                    scaleFactor=scale,
                                    minNeighbors=neighbors,
                                    minSize=(20, 20)
                                )
                            else:
                                faces_rect = dummy_detect(gray, scale, neighbors, (20, 20))
                            
                            if len(faces_rect) > 0:
                                # 使用检测到的第一个区域
                                x, y, w, h = faces_rect[0]
                                x, y, w, h = max(0, x), max(0, y), min(w, gray.shape[1]-x), min(h, gray.shape[0]-y)
                                if w > 10 and h > 10:
                                    face = gray[y:y+h, x:x+w]
                                    try:
                                        aligned_face = align_face(face)
                                        processed_face = preprocess_face_image(aligned_face)
                                        if processed_face is not None and processed_face.size > 0:
                                            faces.append(processed_face)
                                            labels.append(label_id)
                                            valid_images += 1
                                            print(f"使用宽松参数检测到人脸: {image_path}")
                                    except:
                                        pass
                                break
                        except:
                            continue
                    if valid_images > 0:  # 如果找到了人脸，跳出循环
                        break
        
        print(f"从 {dir_name} 加载了 {valid_images} 个可用人脸图像，{failed_images} 个失败，{skipped_files} 个跳过")
        
        label_id += 1
    
    print(f"总共找到 {len(faces)} 个有效的人脸图像用于训练")
    
    # 如果没有找到任何有效图像，提供帮助信息
    if len(faces) == 0:
        print("\n提示：")
        print("- 检查数据集文件夹中是否有图像文件")
        print("- 图像文件应放在以人名命名的子文件夹中")
        print("- 支持的图像格式: JPG, PNG, BMP 等")
        print("- 可以使用 capture_face.py 脚本采集新的人脸图像")
    
    return faces, labels, labels_dict

def train_face_recognizer():
    """
    训练人脸识别器，使用改进的参数和验证
    """
    print("开始训练人脸识别模型...")
    
    # 数据集路径
    training_data_path = os.path.join(os.path.dirname(__file__), 'datasets')
    
    if not os.path.exists(training_data_path):
        print(f"数据集路径不存在: {training_data_path}")
        print("请在 datasets 文件夹中创建以人名命名的子文件夹，并在其中放入该人员的照片")
        return
    
    # 准备训练数据
    faces, labels, labels_dict = prepare_training_data(training_data_path)
    
    if len(faces) == 0:
        print("未找到训练数据，请确保 datasets 文件夹中有正确的数据结构")
        print("数据结构应为: datasets/人名/照片.jpg")
        return
    
    print(f"找到 {len(faces)} 个人脸图像进行训练")
    
    if len(set(labels)) < 2:
        print("警告: 训练数据中只有一类标签")
        print("提示: 人脸识别需要至少两个人的数据才能正常工作")
        print("如果只想识别人脸是否存在，可以考虑创建一个'未知'类别或'非人脸'类别的图像")
        print("或者使用人脸检测而不是人脸识别")
        
        # 询问用户是否继续使用单类标签
        response = input("是否继续使用单类标签进行训练？(y/N): ").strip().lower()
        if response not in ['y', 'yes', '是']:
            print("训练已取消")
            return
    
    # 验证每个人至少有几张图像
    label_counts = {}
    for label in labels:
        label_counts[label] = label_counts.get(label, 0) + 1
    
    min_samples_per_person = min(label_counts.values()) if label_counts else 0
    if min_samples_per_person < 2:
        print(f"警告: 某个人员的样本数量太少 ({min_samples_per_person}张)，可能影响识别效果")
        response = input("是否继续训练？(y/N): ").strip().lower()
        if response not in ['y', 'yes', '是']:
            print("训练已取消")
            return
    
    # 检查 cv2.face 模块是否存在
    if not hasattr(cv2, 'face'):
        print("错误: cv2 模块中没有 'face' 属性")
        print("这通常意味着 OpenCV 是在没有 contrib 模块的情况下编译的")
        print("请安装 opencv-contrib-python: pip install opencv-contrib-python")
        return
    
    try:
        # 创建LBPH人脸识别器，使用更优的参数
        # 调整参数以提高识别准确率
        face_recognizer = cv2.face.LBPHFaceRecognizer_create(
            radius=1, 
            neighbors=8, 
            grid_x=8, 
            grid_y=8
        )
        
        # 训练模型
        print("正在训练模型...")
        face_recognizer.train(faces, np.array(labels))
        
        print("模型训练完成")
        
    except cv2.error as e:
        print(f"OpenCV错误: {str(e)}")
        print("可能的原因: OpenCV版本问题或缺少必要的模块")
        return
    except Exception as e:
        print(f"训练过程中出现错误: {str(e)}")
        return
    
    # 保存模型
    models_dir = os.path.join(os.path.dirname(__file__), 'models')
    if not os.path.exists(models_dir):
        try:
            os.makedirs(models_dir)
        except OSError:
            print(f"无法创建模型目录: {models_dir}")
            return
    
    model_path = os.path.join(models_dir, 'face_recognizer.yml')
    try:
        face_recognizer.save(model_path)
    except Exception as e:
        print(f"保存模型时出现错误: {str(e)}")
        return
    
    # 保存标签字典
    labels_path = os.path.join(models_dir, 'labels_dict.npy')
    try:
        np.save(labels_path, labels_dict)
    except Exception as e:
        print(f"保存标签字典时出现错误: {str(e)}")
        return
    
    print(f"模型已保存到: {model_path}")
    print(f"标签字典已保存到: {labels_path}")
    print(f"识别的人员: {list(labels_dict.keys())}")
    print(f"总共识别 {len(labels_dict)} 个不同的人")
    if len(labels_dict) > 0:
        print(f"训练使用了 {len(faces)} 张图像，平均每人的图像数: {len(faces)/len(labels_dict):.1f}")

def create_sample_dataset():
    """
    创建示例数据集结构
    """
    datasets_dir = os.path.join(os.path.dirname(__file__), 'datasets')
    try:
        if not os.path.exists(datasets_dir):
            os.makedirs(datasets_dir)
            print(f"已创建数据集目录: {datasets_dir}")
        else:
            print(f"数据集目录已存在: {datasets_dir}")
    
        # 创建示例人员文件夹
        sample_person_dir = os.path.join(datasets_dir, '示例人员')
        if not os.path.exists(sample_person_dir):
            os.makedirs(sample_person_dir)
            print(f"已创建示例人员目录: {sample_person_dir}")
            print("请在该目录下放入此人的照片用于训练")
        else:
            print(f"示例人员目录已存在: {sample_person_dir}")
    except OSError as e:
        print(f"创建目录时出现错误: {str(e)}")

def main():
    """
    主函数
    """
    print("=" * 50)
    print("改进版人脸识别训练程序")
    print("优化了图像质量评估、预处理和训练参数")
    print("=" * 50)
    print("1. 创建示例数据集结构")
    print("2. 训练人脸识别模型")
    print("3. 退出")
    print("=" * 50)
    
    while True:
        try:
            choice = input("请选择操作 (1/2/3): ").strip()
            
            if choice == '1':
                print("\n--- 创建示例数据集结构 ---")
                create_sample_dataset()
            elif choice == '2':
                print("\n--- 训练人脸识别模型 ---")
                train_face_recognizer()
            elif choice == '3':
                print("退出程序")
                break
            else:
                print("无效选择，请重新输入")
        except KeyboardInterrupt:
            print("\n\n程序被用户中断")
            break
        except Exception as e:
            print(f"发生错误: {str(e)}")
        
        print("-" * 50)  # 分隔线，提高用户体验

if __name__ == "__main__":
    main()