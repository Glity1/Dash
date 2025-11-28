import tensorflow as tf
import numpy as np
import pickle
import os

# --- 1. 파일 저장 경로 설정 ---
# 현재 스크립트의 절대 경로를 기준으로 'datasets' 폴더를 지정합니다.
current_dir = os.path.dirname(os.path.abspath(__file__))
datasets_dir = os.path.join(current_dir, 'datasets')

# 'datasets' 폴더가 없으면 생성합니다.
if not os.path.exists(datasets_dir):
    os.makedirs(datasets_dir)
    print(f"📁 'datasets' 폴더를 생성했습니다: {datasets_dir}")

pickle_file_path = os.path.join(datasets_dir, 'mini-mnist-1000.pickle')

# --- 2. MNIST 데이터 로드 ---
print("📥 MNIST 데이터셋을 로드 중입니다...")
# MNIST 데이터셋은 Keras에 내장되어 있습니다.
(x_train, y_train), _ = tf.keras.datasets.mnist.load_data()

# --- 3. 1000개의 샘플만 추출 (미니 버전 생성) ---
NUM_SAMPLES = 1000

# 이미지 데이터 (0~1000개)
x_mini = x_train[:NUM_SAMPLES] 

# 레이블 데이터 (0~1000개)
y_mini = y_train[:NUM_SAMPLES] 

# 툴팁 예제 코드가 요구하는 구조에 맞게 딕셔너리로 저장합니다.
# (대부분의 예제는 이미지와 레이블을 요구합니다.)
data_to_pickle = {
    'images': x_mini,
    'labels': y_mini
}

# --- 4. pickle 파일로 저장 ---
print(f"💾 {NUM_SAMPLES}개의 샘플을 pickle 파일로 저장 중입니다...")
try:
    with open(pickle_file_path, 'wb') as f:
        # pickle.HIGHEST_PROTOCOL을 사용하여 호환성을 높입니다.
        pickle.dump(data_to_pickle, f, protocol=pickle.HIGHEST_PROTOCOL)
    print(f"✅ 'mini-mnist-1000.pickle' 파일이 성공적으로 생성되었습니다. (경로: {pickle_file_path})")
    
except Exception as e:
    print(f"❌ 파일 저장 중 오류 발생: {e}")