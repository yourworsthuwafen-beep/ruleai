import subprocess
import sys
import random
def __main__():
    response1 = {
        "res1": "The weather might be windy today",
        "res2": "The weather will be rainy today",
        "res3": 'The weather will be sunny today'
    }
    response2 = {
        "res1": "Arch linux is a Linux distrubution that is famously hard to install because Arch Linux boots without a graphical installer,instead you will have to type manual partitioning commands and such like it or you can use the automated installer archinstall written in python to choose your DE and WM and do drive partitioning there as well.",
        "res2": "Arch linux is a Linux distro mainly used by tech-savvys who want a distro with absolute no bloat and Arch is famous for booting without a graphical installer.",
        "res3": "Arch is a Linux Distro without a graphical installer and famous for absolutely no bloat,it is also joked about constantly in the Linux community for Arch users to always say the phrase \"i use arch btw\"."
        
    }
    response3 = {
        "res1":'Linux is a Unix-Based OS with many variants such as "Debian","Fedora" and many more there is a estimate of over 300 Linux Distros(Distrubutions)',
        "res2": "Linux is Unix-Based,lightweight and, mainly used in old computers and servers.There is many Linux distros(distrubutions),an estimate of how many is over 300 distros."
    }
    response4 = {
        "res1": 'Rule_Ai is a Rule Based AI in Development created by the Arch_Rule_AIs Studio in Maldives'
    }
    response5 = {
        "res1": "To tie a tie,you have to drape the tie over your neck first,then bring the wide end over the front of the narrow end to the left,loop the wide end behind the narrow end, pulling it back to the right.swing the wide end across the left again,creating a horizontal band.pull the wide end up through the neck loop from underneath.Tuck the wide end down through the horizontal loop you created in front.Then tighten."
    }
    response6 = {
        "res1": 'Hello! I am Rule_ai.If you have a question just ask!',
        'res2': 'Hi! If you want to ask me something just type it below!',
        'res3': 'Greetings! I am Rule_ai just ask a question!'
    }
    response7 = {
        'res1': '.EXE Files are executable files mainly used in Windows Systems and are written in a encoded sequence of instructions',
        'res2': '.EXE Files are executable files mainly used in Windows systems to write utility tools,games,web browsers and many more.EXE Files are written in a encoded sequence of instructions.',
        'res3': '.EXE file format is mostly used for programs on DOS, Windows, and other platforms. EXE files contain resources, bitmap graphics, icons, and other components for running an executable program that also resides in the exe file.'
    }
    response8 = {
        'res1': 'Error 404 is The error code for a a page or URL that does not exist or have been moved',
        'res2': 'Error 404 Is a common error in web browsers which mean a website or URL does not  exist or have been moved'
    }
    response9 = {
        'res1': 'Your application is likely not loading due to a internet outage or simply bad internet,to solve this first refresh the page/website and restart your web browser.'
    }
    response10 = {
        'res1': 'Sorry,as you can see i am a ai with limited responses but if you need anything just type "help'
    }
    print('''
Welcome to Rule_ai 1.6.Featuring 17 responses 
INFO:Rule_ai is a Rule-based ai in development
"help" for Keywords
1.5 Update:Error codes searches added
>>>>>>>>>>Rule_ai 1.6<<<<<<<<<<
        ''')
    running = True
    while running:
        matching = False
        printing = False
        ai_ques = input('What do you want to talk about today?:').lower()
        if "exit" in ai_ques:
                sys.exit()
        if 'help' in ai_ques:
            print('''
Keywords:        
    Info of Arch Linux:"arch"
    Info of Linux:"linux"
    Weather:"weather"
    Tie Guide:"to, tie"
    Info of Rule_ai:"rule ai", or "rule_ai"
    Greetings:"hello", or "hi", or "greetings"
    Info of .exe files:"exe", "files"
            ''')
        elif 'weather' in ai_ques:
            weather = random.choice(list(response1.values()))
            print(weather)
            matching = True
            printing = True
            continue
        elif "arch" in ai_ques:
            arch = random.choice(list(response2.values()))
            print(arch)
            matching = True
            printing = True
            continue
        elif 'to' in ai_ques and 'tie' in ai_ques:
            tie = random.choice(list(response5.values()))
            print(tie)
            matching = True
            printing = True
            continue
        elif "linux" in ai_ques:
            linux = random.choice(list(response3.values()))
            print(linux)
            printing = True
            matching = True
            continue
        elif 'rule' in ai_ques and 'ai' in ai_ques:
            ruleaiin = random.choice(list(response4.values()))
            print(ruleaiin)
            matching = True
            printing = True
            continue
        elif 'exe' in ai_ques and 'file' in ai_ques or 'files' in ai_ques or ".exe" in ai_ques:
            exef = random.choice(list(response7.values()))
            print(exef)
            matching = True
            printing = True
            continue
        elif 'error' in ai_ques and '404' in ai_ques:
            fror = random.choice(list(response8.values()))
            print(fror)
            matching = True
            printing = True
        elif 'not' in ai_ques and 'loading' in ai_ques:
            notl = random.choice(list(response9.values()))
            print(notl)
            matching = True
            printing = True
            continue
        elif 'hi' in ai_ques or 'hello' in ai_ques or 'greetings' in ai_ques:
            greeting = random.choice(list(response6.values()))
            print(greeting)
            matching = True
            printing = True
            continue
        elif 'clear' in ai_ques:
            subprocess.run('clear', shell=True)
        elif printing:
            print('\n')
        elif not matching:
            print('Sorry,due to my response limitations i cannot answer that.')
            continue
__main__()