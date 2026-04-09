# Лабораторная работа №4 — выделение контуров (вариант 14)

Вариант 14: оператор Кайяли. Исходные изображения взяты с https://www.slavcorpora.ru.

## Настройки

- SAMPLE_ID: `5580cc1e-8549-40ec-be57-9d0b2525cd35` (manuscripts)
- LIMIT: `3`
- MAX_IMAGE_SIDE: `900`
- THRESHOLD: `80` (подобран опытным путем)

## Формулы

Переход к полутону (взвешенное среднее каналов):

```
Y = 0.299R + 0.587G + 0.114B
```

Оператор Кайяли:

```
Gx = [ [  6,  0, -6 ],
       [  0,  0,  0 ],
       [ -6,  0,  6 ] ]

Gy = [ [ -6,  0,  6 ],
       [  0,  0,  0 ],
       [  6,  0, -6 ] ]

G = sqrt(Gx^2 + Gy^2)
```

## Исходные изображения

| Исходное изображение 1 | Исходное изображение 2 | Исходное изображение 3 |
| --- | --- | --- |
| <img src="lab4_output/outputs/img_01/input.png" width="250"> | <img src="lab4_output/outputs/img_02/input.png" width="250"> | <img src="lab4_output/outputs/img_03/input.png" width="250"> |

## Полутоновое изображение

| Полутоновое изображение 1 | Полутоновое изображение 2 | Полутоновое изображение 3 |
| --- | --- | --- |
| <img src="lab4_output/outputs/img_01/gray.png" width="250"> | <img src="lab4_output/outputs/img_02/gray.png" width="250"> | <img src="lab4_output/outputs/img_03/gray.png" width="250"> |

## Градиентные матрицы (нормализация 0–255)

### Gx

| Gx 1 | Gx 2 | Gx 3 |
| --- | --- | --- |
| <img src="lab4_output/outputs/img_01/gx.png" width="250"> | <img src="lab4_output/outputs/img_02/gx.png" width="250"> | <img src="lab4_output/outputs/img_03/gx.png" width="250"> |

### Gy

| Gy 1 | Gy 2 | Gy 3 |
| --- | --- | --- |
| <img src="lab4_output/outputs/img_01/gy.png" width="250"> | <img src="lab4_output/outputs/img_02/gy.png" width="250"> | <img src="lab4_output/outputs/img_03/gy.png" width="250"> |

### G

| G 1 | G 2 | G 3 |
| --- | --- | --- |
| <img src="lab4_output/outputs/img_01/g.png" width="250"> | <img src="lab4_output/outputs/img_02/g.png" width="250"> | <img src="lab4_output/outputs/img_03/g.png" width="250"> |

## Бинаризация G (порог = 80)

| Бинаризация 1 | Бинаризация 2 | Бинаризация 3 |
| --- | --- | --- |
| <img src="lab4_output/outputs/img_01/g_binary.png" width="250"> | <img src="lab4_output/outputs/img_02/g_binary.png" width="250"> | <img src="lab4_output/outputs/img_03/g_binary.png" width="250"> |

## Как запустить

```
python lab4.py
```
