import math
import random
import sys
import pygame
from colorama import Fore, Style, Back
from functools import lru_cache


pygame.mixer.init()
sys.setrecursionlimit(20000)
esc = -1
flag_music = 0

while esc not in ["quit", "esc"]:
    if flag_music == 1:
        pygame.mixer.music.stop()
    steam = rand = x = moo = koo = c = d = ee = ss = oko = omo = com = dom = slog = mus = starter = -1


    def print_rules():
        print('\nПравила.\nИгра идёт против компьютера.\n'
              'Побеждает тот, кто первее делает больше определённого числа камней.\n'
              'Чтобы сходить нужно писать так (без кавычек): "a+b" или "a*b", где\n'
              'a — это количество камней в выбранной куче, "+b" или "*b" — ход.\n'
              'Можно попросить у компьютера совета словом: "совет" без кавычек.\n'
              'Оценщик позиции показывает, что произойдёт, если ты и компьютер\n'
              'будете применять только сильнейшие ходы.\n')


    print('Если хотите узнать правила игры, пишите: "правила" без кавычек.')

    while starter == -1:
        try:
            while moo not in range(1, 9):
                moo = input('ход +m (от 1 до 8):')
                if moo == 'правила':
                    print_rules()
                else:
                    moo = int(moo)
            while oko not in range(1, 9) or oko == moo:
                oko = input('ход +ok (от 1 до 8), ok не равно m:')
                if oko == 'правила':
                    print_rules()
                else:
                    oko = int(oko)
            while koo not in range(2, 5):
                koo = input('ход *k (от 2 до 4):')
                if koo == 'правила':
                    print_rules()
                else:
                    koo = int(koo)
            while omo not in range(2, 5) or omo == koo:
                omo = input('ход *om (от 2 до 4): om не равно k:')
                if omo == 'правила':
                    print_rules()
                else:
                    omo = int(omo)
            while com not in range(1, 21):
                com = input('камней в куче c (от 1 до 20):')
                if com == 'правила':
                    print_rules()
                else:
                    com = int(com)
                    c = com
            while dom not in range(1, 21) or dom == com:
                dom = input('камней в куче d (от 1 до 20) не равно количеству камней в куче с:')
                if dom == 'правила':
                    print_rules()
                else:
                    dom = int(dom)
                    d = dom
            while ee not in range(1000, 1501):
                ee = input('до скольки камней играем (от 1000 до 1500):')
                if ee == 'правила':
                    print_rules()
                else:
                    ee = int(ee)
            while slog not in range(8):
                print('выбери сложность — 0(случайный), 1(чайниковский), 2(легкий), 3(нормальный),')
                print('4(сложный), 5(экстремальный), 6(компьютерный)')
                slog = input('7(компьютер читер) — [напиши число!]:')
                if slog == 'правила':
                    print_rules()
                else:
                    slog = int(slog)
            while mus != '-' and mus != '+':
                mus = input('музыка — введите -(выключена) или +(включена):')
                if mus == 'правила':
                    print_rules()
            starter = 1
        except ValueError:
            print(Fore.RED + 'Можешь ввести число без лишних символов? :)' + Style.RESET_ALL)
    om = max(koo, omo)
    k = min(koo, omo)
    m = max(moo, oko)
    ok = min(moo, oko)
    print('Играем до ' + str(ee) + ' камней, удачи! :)')
    print(c, d)


    @lru_cache(None)
    def f(a, b):
        if a + b >= ee:
            return 0
        t = [f(a * om, b), f(a, b * om), f(a * k, b), f(a, b * k), f(a + m, b), f(a, b + m), f(a + ok, b), f(a, b + ok)]
        q = [z for z in t if z <= 0]
        if q:
            return -max(q) + 1
        else:
            return -max(t)


    if slog == 0:
        slog = random.randint(1, 7)
    if 1 <= slog <= 5:
        steam = math.floor(ee / (om ** (0.35 * slog))) + com + dom
    if slog == 6:
        steam = com + dom
    king = 6 - slog
    rand_mus = random.randint(1, 2)
    if mus == '+':
        flag_music = 1
        if slog == 7:
            pygame.mixer.music.load("доп/Lind Erebros - Volcano.mp3")
            pygame.mixer.music.play(-1)
        if slog == 6:
            pygame.mixer.music.load("доп/hell_bloodbath.mp3")
            pygame.mixer.music.play(-1)
        if slog == 5:
            pygame.mixer.music.load("доп/Dj-Nate Theory Of Everything 2.mp3")
            pygame.mixer.music.play(-1)
        if slog == 4:
            pygame.mixer.music.load("доп/Dj-Nate Electrodynamix.mp3")
            pygame.mixer.music.play(-1)
        if slog == 3:
            pygame.mixer.music.load("доп/Waterflame Hexagon Force.mp3")
            pygame.mixer.music.play(-1)
        if slog == 2:
            pygame.mixer.music.load("доп/Waterflame Geometry Dominator.mp3")
            pygame.mixer.music.play(-1)
        if slog == 1:
            pygame.mixer.music.load("доп/Waterflame Jumper.mp3")
            pygame.mixer.music.play(-1)
    else:
        flag_music = 0
    while c + d < ee:
        if f(c, d) < 0:
            losinger = str(-(f(c, d)))
            print(Fore.BLACK + Back.RED + 'Твоё поражение через ' + losinger + ' :(' + Style.RESET_ALL)
        if f(c, d) > 0:
            print(Fore.BLACK + Back.GREEN + 'Твоя победа через ' + str(f(c, d)) + ' :)' + Style.RESET_ALL)
        x = input("Ходи:")
        while (x != str(c) + '+' + str(m)) and (x != str(d) + '+' + str(m)) and (x != str(c) + '*' + str(k)) and \
                (x != str(d) + '*' + str(k)) and (x != str(c) + '+' + str(ok)) and (x != str(d) + '+' + str(ok)) and \
                (x != str(c) + '*' + str(om)) and (x != str(d) + '*' + str(om)) and (x != 'совет'):
            x = input(Fore.RED + "Ходи нормально!" + Style.RESET_ALL)
        if x == str(c) + '+' + str(m):
            c += m
        if x == str(c) + '*' + str(k):
            c *= k
        if x == str(d) + '+' + str(m):
            d += m
        if x == str(d) + '*' + str(k):
            d *= k
        if x == str(c) + '+' + str(ok):
            c += ok
        if x == str(d) + '+' + str(ok):
            d += ok
        if x == str(c) + '*' + str(om):
            c *= om
        if x == str(d) + '*' + str(om):
            d *= om
        if x != 'совет':
            print("Твой ход:", c, d)
        if f(c, d) == 0:
            print(Fore.CYAN + 'Это твоя победа! :) Круто!' + Style.RESET_ALL)
            break
        if slog == 7:
            print('Компьютер сходил так:' + str(c) + '+5000')
            c += 5000
            print(str(c), str(d))
            print(Fore.RED + 'Компьютер победил, он же читерил)' + Style.RESET_ALL)
            break
        u = [f(c + m, d), f(c, d + m), f(c * k, d), f(c, d * k), f(c + ok, d), f(c, d + ok), f(c * om, d), f(c, d * om)]
        minus = [aa for aa in u if aa <= 0]
        sluch = random.randint(1, 5)
        if sluch <= king and c + d < steam and x != 'совет':
            if slog == 1:
                rand = random.randint(1, 4)
            else:
                rand = random.randint(1, 8)
            if rand == 1:
                c += m
                ss = str(c - m) + '+' + str(m)
            if rand == 2:
                d += m
                ss = str(d - m) + '+' + str(m)
            if rand == 3:
                c += ok
                ss = str(c - ok) + '+' + str(ok)
            if rand == 4:
                d += ok
                ss = str(d - ok) + '+' + str(ok)
            if rand == 5:
                c *= k
                ss = str(c // k) + '*' + str(k)
            if rand == 6:
                d *= k
                ss = str(d // k) + '*' + str(k)
            if rand == 7:
                c *= om
                ss = str(c // om) + '*' + str(om)
            if rand == 8:
                d *= om
                ss = str(d // om) + '*' + str(om)
            print('Компьютер сходил так:', ss)
            print("Ход компьютера:", c, d)
        elif x != 'совет':
            cnt = 0
            if minus:
                ii = max(minus)
            else:
                ii = max(u)
            if f(c * om, d) == ii and cnt == 0:
                c *= om
                cnt += 1
                ss = str(c // om) + '*' + str(om)
            if f(c, d * om) == ii and cnt == 0:
                d *= om
                cnt += 1
                ss = str(d // om) + '*' + str(om)
            if f(c * k, d) == ii and cnt == 0:
                c *= k
                cnt += 1
                ss = str(c // k) + '*' + str(k)
            if f(c, d * k) == ii and cnt == 0:
                d *= k
                cnt += 1
                ss = str(d // k) + '*' + str(k)
            if f(c + m, d) == ii and cnt == 0:
                c += m
                cnt += 1
                ss = str(c - m) + '+' + str(m)
            if f(c, d + m) == ii and cnt == 0:
                d += m
                cnt += 1
                ss = str(d - m) + '+' + str(m)
            if f(c + ok, d) == ii and cnt == 0:
                c += ok
                cnt += 1
                ss = str(c - ok) + '+' + str(ok)
            if f(c, d + ok) == ii and cnt == 0:
                d += ok
                cnt += 1
                ss = str(d - ok) + '+' + str(ok)
            print('Компьютер сходил так:', ss)
            print("Ход компьютера:", c, d)
        else:
            cnt = 0
            if minus:
                ii = max(minus)
            else:
                ii = max(u)
            if f(c * om, d) == ii and cnt == 0:
                cnt += 1
                ss = str(c) + '*' + str(om)
            if f(c, d * om) == ii and cnt == 0:
                cnt += 1
                ss = str(d) + '*' + str(om)
            if f(c * k, d) == ii and cnt == 0:
                cnt += 1
                ss = str(c) + '*' + str(k)
            if f(c, d * k) == ii and cnt == 0:
                cnt += 1
                ss = str(d) + '*' + str(k)
            if f(c + m, d) == ii and cnt == 0:
                cnt += 1
                ss = str(c) + '+' + str(m)
            if f(c, d + m) == ii and cnt == 0:
                cnt += 1
                ss = str(d) + '+' + str(m)
            if f(c + ok, d) == ii and cnt == 0:
                cnt += 1
                ss = str(c) + '+' + str(ok)
            if f(c, d + ok) == ii and cnt == 0:
                cnt += 1
                ss = str(d) + '+' + str(ok)
            print('Сильнейшим ходом будет:', ss)

        if f(c, d) == 0:
            print(Fore.MAGENTA + 'компьютер победил :) неудивительно!' + Style.RESET_ALL)

    teta = ['чайниковский', 'легкий', 'нормальный', 'сложный', 'экстремальный', 'компьютерный', 'невозможный']
    print(Fore.YELLOW + 'это был ' + teta[slog - 1] + ' уровень' + Style.RESET_ALL)

    esc = input('Напиши "esc" или "quit", чтобы завершить программу\n'
                'или нажми enter, чтобы продолжить играть:')
