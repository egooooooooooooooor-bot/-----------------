import cv2
import os


import numpy as np
import matplotlib.pyplot as plt

# Папка для сохранения кадров
output_folder = '123'
os.makedirs(output_folder, exist_ok=True)

# Открываем видео
cap = cv2.VideoCapture("C:/Users/Егор/Downloads/exp4_.mp4")

if not cap.isOpened():
    print("Не удалось открыть видео")
    exit()

frame_index = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break  # конец видео

    # Сохраняем кадр как изображение
    filename = os.path.join(output_folder, f'frame_{frame_index:06d}.png')
    cv2.imwrite(filename, frame)
    frame_index += 1

print(f"Извлечено {frame_index} кадров.")

cap.release()

# # Параметры
# r_min = 5e-6    # минимальный радиус капли (м)
# r_max = 50e-6   # максимальный радиус капли (м)
# n_bins = 20     # количество размерных классов

# # Размеры капель (радиусы)
# r = np.logspace(np.log10(r_min), np.log10(r_max), n_bins)
# dr = np.diff(r, append=r[-1]*1.1)  # ширина бинов

# # Функция для расчета скорости оседания по Стоксу
# def settling_velocity(radius, rho=1000, mu=1.8e-5, g=9.81):
#     return (2/9) * (radius**2) * rho * g / mu  # м/с

# # Расчет коэффициентов коагуляции
# def coagulation_kernel(r):
#     n = len(r)
#     K = np.zeros((n,n))
#     epsilon = 0.01  # турбулентность, м^2/с^3

#     v = settling_velocity(r)  # скорости оседания

#     for i in range(n):
#         for j in range(n):
#             # Турбулентный коэффициент по Saffman-Turner
#             K_turb = 1.3 * (epsilon**0.5) * (r[i] + r[j])**3
#             # Гравитационный коэффициент
#             K_grav = np.pi * (r[i] + r[j])**2 * abs(v[i] - v[j])
#             K[i,j] = K_turb + K_grav
#     return K

# # Начальное распределение концентрации по размерам (лог-нормальное)
# def initial_concentration(r, N_total=1e8, rm=15e-6, sigma=1.5):
#     # rm - средний радиус, sigma - ширина распределения
#     pdf = (1/(r * sigma * np.sqrt(2*np.pi))) * np.exp(- (np.log(r/rm))**2 / (2*sigma**2))
#     conc = pdf / pdf.sum() * N_total  # нормируем по общему числу частиц
#     return conc

# # Модель коагуляции (явное Эйлерово интегрирование)
# def coagulation_model(n0, K, dt, t_end):
#     n = n0.copy()
#     n_history = [n.copy()]
#     t = 0
#     while t < t_end:
#         dn = np.zeros_like(n)
#         for i in range(len(n)):
#             # Приращение из-за слияния меньших частиц
#             gain = 0.0
#             for j in range(i):
#                 k = i - j - 1  # индекс для пары (j, k)
#                 if k >= 0 and k < len(n):
#                     gain += 0.5 * K[j,k] * n[j] * n[k]
#             # Потеря частиц из-за коагуляции с любыми другими
#             loss = n[i] * np.sum(K[i,:] * n)
#             dn[i] = dt * (gain - loss)
#         n += dn
#         n = np.maximum(n, 0)
#         n_history.append(n.copy())
#         t += dt
#     return np.array(n_history)

# # Основной расчет
# N_total = 1e8  # общее число частиц, частиц/м^3
# n0 = initial_concentration(r, N_total)
# K = coagulation_kernel(r)

# dt = 1.0   # шаг по времени, секунды
# t_end = 3600  # время моделирования, секунд (1 час)

# history = coagulation_model(n0, K, dt, t_end)

# # Визуализация результата
# time_points = [0, int(t_end/4), int(t_end/2), -1]
# plt.figure(figsize=(8,6))
# for i in time_points:
#     plt.plot(r*1e6, history[i], label=f't={i*dt:.0f} s')
# plt.xscale('log')
# plt.yscale('log')
# plt.xlabel('Радиус капли, мкм')
# plt.ylabel('Концентрация, частиц/м³')
# plt.title('Динамика коагуляции капель 5-50 µм')
# plt.legend()
# plt.grid(True, which='both')
# plt.show()
# Укажите путь к вашему видео файлу
#video_path = "C:/Users/Егор/Desktop/Институт/Видео вторая статья/exp_24.mp4" # замените на ваш путь

# Папка для сохранения кадров
output_dir = 'кадры'
os.makedirs(output_dir, exist_ok=True)

# Открываем видео
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Не удалось открыть видео")
    exit()

frame_number = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break  # конец видео

    # Сохраняем кадр как изображение
    filename = os.path.join(output_dir, f'frame_{frame_number:06d}.jpg')
    cv2.imwrite(filename, frame)
    frame_number += 1

print(f"Всего сохранено кадров: {frame_number}")

cap.release()




# Укажите путь к вашему видео файлу
#video_path = "C:/Users/Егор/Downloads/Telegram Desktop/26421_1_181.mp4" # замените на ваш путь

