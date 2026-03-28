import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
from time import sleep 
from random import choice 



words_by_level = {
    "easy": ["cat", "dog", "buff", "milk", "bag"],
    "medium": ["banana", "school", "friend", "window", "color"],
    "hard": ["technology", "university", "information", "go", "imagination"]}



duration = 5 # длительность записи
sample_rate = 44100 # частота диксретизации 
def record(): # функция для записи речи
    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моноканал
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")

print('игра началась')
print("Вы увидете слово, должны перевести его и произнести")
lang = input("Введите уровень сложности: (easy, medium, hard)")
point = 0
mistake = 0
while True:
    if lang == 'easy':
        word = choice(words_by_level["easy"])
    if lang == 'medium':
        word = choice(words_by_level["medium"])
    if lang == 'hard':
        word = choice(words_by_level["hard"])
    if mistake == 3 or point == 5:
        break



    print(word)
    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моноканал
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")
    translator = Translator() # переводчик записи
    recognizer = sr.Recognizer() # распознавание речи и вывод её в тексте 
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en")                                
        if text == word:
            print("Ты сказал:", text)
            print("+1 point")
            point += 1
            print("Ошибок", mistake)
            print("Баллов", point)

        elif text != word:
            print("Ты сказал:", text)
            print("Текст не совпадает с загаданным словом")
            print("+1 mistake ")
            mistake += 1
            print("Ошибок", mistake)
            print("Баллов", point)

    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Текст не был распознан")
            print("+1 mistake ")
            mistake += 1
            print("Ошибок", mistake)
            print("Баллов", point)
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
        print(1)


    """if lang == 'en':
        translated = translator.translate(text, dest='en')  # здесь 'en' — это английский
        print("🌍 Вы сказали:", translated.text)
        print("🌍 Перевод на английский:", translated.text)
    else:
        print("Указано значение, не поддающееся обработке!")"""
#logic of lozing
print(f"Итоговый счёт: {point}:{mistake}")
if mistake == 3 and (point < 5 and point != 0):
    print("Упс... видимо, вы плохи в произношении английских слов")
elif mistake == 3 and point == 0:
    print("Вы не имеете навыков произношения")
#logic of win
elif (mistake < 3 and mistake != 0) and point == 5:
    print("Вы уже имеет навыки произношения")
elif mistake == 0 and point == 5:
    print("Ваши навыки произношения на высоком уровне!")
