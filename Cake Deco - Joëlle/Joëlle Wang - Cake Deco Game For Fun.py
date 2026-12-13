# Joëlle Wang
# Making a game for fun - Cake Deco!
# 6/5/25 - 6/12/25
# Can I finish this before the 16th?
import random

# Imports
import pygame
pygame.init()
from pygame import mixer
mixer.init() # Sound/music
pygame.font.init() # fonts

# Images
redVelvetBase = pygame.image.load("red_velvet_cake_base.png")
chocolateBase = pygame.image.load("chocolate_cake_base.png")
vanillaBase = pygame.image.load("vanilla_cake_base.png")
randomBase = pygame.image.load("random_cake_base.png")

chocoMixPreFill = pygame.image.load("choco_caramel_swirl.png") # these are only previews
chocoBluePreFill = pygame.image.load("chocolate_blueberry_image.png")
vaniMangoPreFill = pygame.image.load("lemonormango_vanilla_image.png")
cookieCreamPreFill = pygame.image.load("oreo_or_something_filling_image.png") # more like cookie cream
vaniStrawPreFill = pygame.image.load("vanilla_strawberry_image.png")
randomPreFill = pygame.image.load("unknown_random_image_filling.png") # has a chance of rainbow!

chocoSwirlFilling = pygame.image.load("filling_choco_swirl.png") # actual fillings
chocoBlueFilling = pygame.image.load("filling_choco_blueberry.png")
vaniMangoFilling = pygame.image.load("filling_vani_mango_or_lemon.png")
cookieCreamFilling = pygame.image.load("filling_oreo_or_cream_cookie.png")
vaniStrawFilling = pygame.image.load("filling_straw_vani.png")
rainbowFilling = pygame.image.load("filling_rainbow_surprise.png") # surprise filling, only when you get on it at random

vaniPreFrost = pygame.image.load("prefrost_vanilla.png")
chocoPreFrost = pygame.image.load("prefrost_chocolate.png")
strawPreFrost = pygame.image.load("prefrost_strawberry.png")
lemonPreFrost = pygame.image.load("prefrost_lemon.png")
randomPreFrost = pygame.image.load("prefrost_at_random.png")
noPreFrost = pygame.image.load("noprefrost.png")

vaniFrost = pygame.image.load("vani_frost.png")
chocoFrost = pygame.image.load("choco_frost.png")
strawFrost = pygame.image.load("straw_frost.png")
lemonFrost = pygame.image.load("lemon_frost.png")
rainbowFrost = pygame.image.load("rainbow_frosting.png")

preExtraCandle = pygame.image.load("PreExtra_candle.png")
preExtraCherry = pygame.image.load("PreExtra_Cherry.png")
preExtraRandom = pygame.image.load("preextra_random.png")
preExtraNone = pygame.image.load("Pre_Extra_None.png")

extraCandle = pygame.image.load("extra_candle.png")
extraCherry = pygame.image.load("cherry_extra.png")
extraRainbow = pygame.image.load("rainbow_extra.png") # only a chance when they chose random

# Music/Sound
click = mixer.Sound("pop_click.mp3")

# Clock
myClock = pygame.time.Clock()

# Colours/screen
RED = (255,0,0)
ORANGE = (255,128,0)
YELLOW = (255,255,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
PURPLE = (127,0,255)
BLACK = (0,0,0)
WHITE = (255,255,255)
GRAY = (221,234,246) # yes I copy pasted from my frog fruit game
CORAL = (255,158,158)
PINKHOVER = (240,200,223)
MENUBROWN = (101,61,9)
WHITEMENU = (255,240,227)
LIGHTGRAY = (218,209,211)

SIZE = (1000,700)
screen = pygame.display.set_mode(SIZE)

# Set up text
pygame.font.init()
smallText = pygame.font.SysFont("bahnschrift",30)
okText = pygame.font.SysFont("bahnschrift",55)
inkFreeText = pygame.font.SysFont("inkfree",75)
bigText = pygame.font.SysFont("bahnschrift",100)

# Set up screen modes/1 and 0 for things
mainMenuScreen = 1
musicMenuScreen = 0
cakeMenuScreen = 0
noteMenuScreen = 0
music = 1

playClick = 0
musicClick = 0
cakeClick = 0
noteClick = 0

chooseCake = 0 # if a cake was clicked
fillingScreen = 0
fillingChoose = 0
frostingScreen = 0
frostingChoose = 0
extraScreen = 0
extraChoose = 0
finalCakeScreen = 0

# Arrays


# Buttons
playRect = pygame.Rect(150,400,200,100)
musicRect = pygame.Rect(450,400,200,100)
cakeRect = pygame.Rect(750,400,200,100)
noteRect = pygame.Rect(150,550,200,100)
quitRect = pygame.Rect(450,550,200,100)
backRect = pygame.Rect(30,30,75,75) # not existing yet now it does
musicOnRect = pygame.Rect(150,250,250,150)
musicOffRect = pygame.Rect(600,250,250,150)
nextRect = pygame.Rect(825, 600, 150, 75)
cake1Rect = pygame.Rect(250,150,200,200)
cake2Rect = pygame.Rect(550,150,200,200)
cake3Rect = pygame.Rect(250,450,200,200)
cake4Rect = pygame.Rect(550,450,200,200)

filling1Rect = pygame.Rect(100,150,200,200)
filling2Rect = pygame.Rect(400,150,200,200)
filling3Rect = pygame.Rect(700,150,200,200)
filling4Rect = pygame.Rect(100,380,200,200)
filling5Rect = pygame.Rect(400,380,200,200)
filling6Rect = pygame.Rect(700,380,200,200)

frost1Rect = pygame.Rect(100,150,200,200) # again, copy pasted from fillings
frost2Rect = pygame.Rect(400,150,200,200)
frost3Rect = pygame.Rect(700,150,200,200)
frost4Rect = pygame.Rect(100,380,200,200)
frost5Rect = pygame.Rect(400,380,200,200)
frost6Rect = pygame.Rect(700,380,200,200)

extra1Rect = pygame.Rect(250, 150, 200, 200)
extra2Rect = pygame.Rect(550, 150, 200, 200)
extra3Rect = pygame.Rect(250, 450, 200, 200)
extra4Rect = pygame.Rect(550, 450, 200, 200)
backMenuRect = pygame.Rect(25, 600, 165, 75)

playHover = WHITE # hover effects
musicHover = WHITE
cakeHover = WHITE
noteHover = WHITE
quitHover = WHITE
backHover = WHITE
musicOnHover = WHITE
musicOffHover = GRAY
nextHover = WHITE

cake1Hover = WHITE
cake2Hover = WHITE
cake3Hover = WHITE
cake4Hover = WHITE

filling1Hover = LIGHTGRAY # light gray or we can't see the white fillings
filling2Hover = LIGHTGRAY
filling3Hover = LIGHTGRAY
filling4Hover = LIGHTGRAY
filling5Hover = LIGHTGRAY
filling6Hover = LIGHTGRAY

frost1Hover = WHITE
frost2Hover = WHITE
frost3Hover = WHITE
frost4Hover = WHITE
frost5Hover = WHITE
frost6Hover = WHITE

extra1Hover = WHITE
extra2Hover = WHITE
extra3Hover = WHITE
extra4Hover = WHITE

backMenuHover = WHITE

# Functions for each screens
def menuScreen(screen):
    pygame.draw.rect(screen, WHITEMENU,(0,0,1000,700)) # Menu Background
    pygame.draw.rect(screen,CORAL,(0,330,1000,400))
    pygame.draw.circle(screen,CORAL,(50,350),100)
    pygame.draw.circle(screen,CORAL,(250,350),100)
    pygame.draw.circle(screen,CORAL,(450,350),100)
    pygame.draw.circle(screen,CORAL,(650,350),100)
    pygame.draw.circle(screen,CORAL,(850,350),100)
    pygame.draw.circle(screen,CORAL,(1050,350),100)

    pygame.draw.rect(screen, playHover,(150,400,200,100)) # PLAY
    playText = okText.render("PLAY", 1, MENUBROWN)  # the shadow of the text
    screen.blit(playText, (185, 425))

    pygame.draw.rect(screen, musicHover,(450,400,200,100)) # SETTINGS for music
    musicText = okText.render("MUSIC", 1, MENUBROWN)  # the shadow of the text
    screen.blit(musicText, (470, 425))

    pygame.draw.rect(screen, cakeHover,(750,400,200,100)) # CAKE IMAGES
    cakeText = okText.render("CAKE", 1, MENUBROWN)  # the shadow of the text
    screen.blit(cakeText, (780, 425))

    pygame.draw.rect(screen, noteHover,(150,550,200,100)) # MESSAGE
    noteText = okText.render("NOTE", 1, MENUBROWN)  # the shadow of the text
    screen.blit(noteText, (180, 575))

    pygame.draw.rect(screen, quitHover,(450,550,200,100)) # QUIT
    quitText = okText.render("QUIT", 1, MENUBROWN)  # the shadow of the text
    screen.blit(quitText, (490, 575))

    gameMenuText = bigText.render("Cake Deco",1, MENUBROWN)  # the shadow of the text
    screen.blit(gameMenuText, (100, 50))

def gameScreen1(screen): #cake
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))
    gameText = okText.render("CHOOSE A CAKE TO START", 1, MENUBROWN)
    screen.blit(gameText, (200, 50))

    pygame.draw.rect(screen, cake1Hover,(250,150,200,200))
    screen.blit(redVelvetBase,(250,125))

    pygame.draw.rect(screen, cake2Hover,(550,150,200,200))
    screen.blit(chocolateBase,(550,125))

    pygame.draw.rect(screen, cake3Hover,(250,450,200,200))
    screen.blit(vanillaBase,(250,425))

    pygame.draw.rect(screen, cake4Hover,(550,450,200,200))
    screen.blit(randomBase,(550,425))

    nextButton(screen)
    backButton(screen) # cake

def gameScreen2(screen): # choosing fillings (prefill images)
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))

    chooseFilingText = bigText.render("CHOOSE A FILLING", 1, MENUBROWN)  # the shadow of the text
    screen.blit(chooseFilingText, (75,25))
    pygame.draw.rect(screen, filling1Hover,(100,150,200,200))
    screen.blit(chocoMixPreFill,(100,150))

    pygame.draw.rect(screen, filling2Hover,(400,150,200,200))
    screen.blit(chocoBluePreFill,(400,150))

    pygame.draw.rect(screen, filling3Hover,(700,150,200,200))
    screen.blit(vaniMangoPreFill,(700,150))

    pygame.draw.rect(screen, filling4Hover,(100,380,200,200))
    screen.blit(cookieCreamPreFill,(100,380))

    pygame.draw.rect(screen, filling5Hover,(400,380,200,200))
    screen.blit(vaniStrawPreFill,(400,380))

    pygame.draw.rect(screen, filling6Hover,(700,380,200,200))
    screen.blit(randomPreFill,(700,380))
    nextButton(screen)

def gameScreen3(screen):
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))
    chooseFrostText = bigText.render("ANY FROSTING?", 1, MENUBROWN)  # the shadow of the text
    screen.blit(chooseFrostText, (140,25))
    pygame.draw.rect(screen, frost1Hover, (100, 150, 200, 200)) # haha copy pasted from gameScreen2
    screen.blit(vaniPreFrost, (100, 150))

    pygame.draw.rect(screen, frost2Hover, (400, 150, 200, 200))
    screen.blit(chocoPreFrost, (400, 150))

    pygame.draw.rect(screen, frost3Hover, (700, 150, 200, 200))
    screen.blit(strawPreFrost, (700, 150))

    pygame.draw.rect(screen, frost4Hover, (100, 380, 200, 200))
    screen.blit(lemonPreFrost, (100, 380))

    pygame.draw.rect(screen, frost5Hover, (400, 380, 200, 200))
    screen.blit(randomPreFrost, (400, 380))

    pygame.draw.rect(screen, frost6Hover, (700, 380, 200, 200))
    screen.blit(noPreFrost, (700, 380))
    nextButton(screen)

def gameScreen4(screen):
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))
    chooseExtraText = bigText.render("DECO?", 1, MENUBROWN)  # the shadow of the text
    screen.blit(chooseExtraText, (350, 25))

    pygame.draw.rect(screen, extra1Hover, (250, 150, 200, 200)) # yes these copy pasted from game screen 1
    screen.blit(preExtraCandle, (250, 150))

    pygame.draw.rect(screen, extra2Hover, (550, 150, 200, 200))
    screen.blit(preExtraCherry, (550, 150))

    pygame.draw.rect(screen, extra3Hover, (250, 450, 200, 200))
    screen.blit(preExtraRandom, (250, 450))

    pygame.draw.rect(screen, extra4Hover, (550, 450, 200, 200))
    screen.blit(preExtraNone, (550, 450))
    nextButton(screen)

def endCake(screen):
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))
    pygame.draw.rect(screen, WHITEMENU,(0,0,1000,300))
    endText = bigText.render("DONE!", 1, MENUBROWN)  # the shadow of the text
    screen.blit(endText, (350, 25))
    pygame.draw.rect(screen, WHITE,(400,450,200,50))
    pygame.draw.rect(screen, backMenuHover, (25, 600, 165, 75))
    toMenuText = okText.render("MENU", 1, MENUBROWN)
    screen.blit(toMenuText, (33, 615))

def nextButton(screen):
    pygame.draw.rect(screen, nextHover, (825, 600, 150, 75))
    nextText = okText.render("NEXT", 1, MENUBROWN)
    screen.blit(nextText, (833, 615))

def musicScreen(screen):
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))
    musicText = bigText.render("MUSIC", 1, MENUBROWN)
    screen.blit(musicText, (355, 50))
    pygame.draw.rect(screen, musicOnHover, (150,250,250,150)) # on button
    musicText = bigText.render("ON", 1, MENUBROWN)
    screen.blit(musicText, (200,280))
    pygame.draw.rect(screen, musicOffHover, (600,250,250,150)) # off button
    musicText = bigText.render("OFF", 1, MENUBROWN)
    screen.blit(musicText, (635,280))

    backButton(screen)

def cakeScreen(screen):
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))
    cakeText = bigText.render("CAKE", 1, MENUBROWN) # the big text
    screen.blit(cakeText, (375, 30))

    pygame.draw.rect(screen, WHITEMENU, (100,150,200,200)) # all kinds of cake below
    screen.blit(redVelvetBase,(100,150))
    screen.blit(chocoSwirlFilling, (100, 150))
    screen.blit(lemonFrost, (100, 150))
    screen.blit(extraCherry, (100, 150))

    pygame.draw.rect(screen, WHITEMENU, (400, 150, 200, 200))
    screen.blit(chocolateBase, (400, 150))
    screen.blit(vaniStrawFilling, (400, 150))

    pygame.draw.rect(screen, WHITEMENU, (700, 150, 200, 200))
    screen.blit(vanillaBase, (700, 150))
    screen.blit(rainbowFilling, (700, 150))
    screen.blit(vaniFrost, (700, 150))
    screen.blit(extraRainbow, (700, 150))

    pygame.draw.rect(screen, WHITEMENU, (100, 400, 200, 200))
    screen.blit(chocolateBase, (100, 400))
    screen.blit(vaniMangoFilling, (100, 400))
    screen.blit(lemonFrost, (100, 400))

    pygame.draw.rect(screen, WHITEMENU, (400, 400, 200, 200))
    screen.blit(redVelvetBase, (400, 400))
    screen.blit(chocoFrost, (400, 400))
    screen.blit(extraCherry, (400, 400))

    pygame.draw.rect(screen, WHITEMENU, (700, 400, 200, 200))
    screen.blit(chocolateBase, (700, 400))
    screen.blit(chocoBlueFilling, (700,400))
    screen.blit(chocoFrost, (700, 400))
    screen.blit(extraCandle, (700, 400))

    cakeText = okText.render("THESE ARE JUST EXAMPLES", 1, MENUBROWN)  # the big text
    screen.blit(cakeText, (150, 630))
    backButton(screen)

def noteScreen(screen):
    pygame.draw.rect(screen, CORAL,(0,0,1000,700))
    noteText = bigText.render("NOTE", 1, WHITEMENU)
    screen.blit(noteText, (375, 50))
    noteText1 = okText.render("This game was made by accident.", 1, MENUBROWN)
    screen.blit(noteText1, (100, 175))
    #noteText2 = okText.render("This game is made by a student.",1,MENUBROWN) # too tight to include, sorry.
    #screen.blit(noteText2,(100,220))
    noteText3 = okText.render("Music: Joëlle", 1, MENUBROWN)
    screen.blit(noteText3, (100, 300))
    noteText4 = okText.render("Concept: same student", 1, MENUBROWN)
    screen.blit(noteText4, (100, 400))
    noteText5 = okText.render("Code: still the same", 1, MENUBROWN)
    screen.blit(noteText5, (100, 500))
    noteText6 = okText.render("Graphics: you should know by now", 1, MENUBROWN)
    screen.blit(noteText6, (100, 600))
    backButton(screen)

def backButton(screen):
    pygame.draw.rect(screen, backHover,(30,30,75,75))
    nextText = bigText.render("<", 1, MENUBROWN)
    screen.blit(nextText, (45,20))

while True:
    pygame.display.flip()
    for event in pygame.event.get():  # Read events
        if event.type == pygame.QUIT:  # quit (x button?)
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:  # check for mouse press
            mx, my = event.pos
            if mainMenuScreen == 1:
                if mx >= 0 and mx <= 1000 and my >= 0 and my <= 700:  # if click anywhere on the screen plays sound
                    if music == 1:
                        click.play()
                if mx >= 150 and mx <= 350 and my >= 400 and my <= 500:
                    playClick = 1
                    mainMenuScreen = 0  # forgot this wow
                    if music == 1:
                        click.play() #sound effect
                if mx >= 450 and mx <= 650 and my >= 400 and my <= 500:
                    musicClick = 1
                    mainMenuScreen = 0
                    if music == 1:
                        click.play()
                if mx >= 750 and mx <= 950 and my >= 400 and my <= 500:
                    cakeClick = 1
                    mainMenuScreen = 0
                    if music == 1:
                        click.play()
                if mx >= 150 and mx <= 350 and my >= 550 and my <= 650:
                    noteClick = 1
                    mainMenuScreen = 0
                    if music == 1:
                        click.play()
            if mx >= 450 and mx <= 650 and my >= 550 and my <= 650:
                    mainMenuScreen = 0
                    if music == 1:
                        click.play()
                    pygame.quit()  # yes this game has a quit button
            if mx >= 30 and mx <= 105 and my >= 30 and my <= 105 and mainMenuScreen == 0:  # back button clicked
                playClick = 0
                musicClick = 0
                cakeClick = 0
                noteClick = 0
                mainMenuScreen = 1
                chooseCake = 0 # reset which cake was selected
                menuScreen(screen)
                if music == 1:
                    click.play()
            if musicClick == 1: # yess
                if mx >= 150 and mx <= 400 and my >= 250 and my <= 400:
                    music = 1
                    if music == 1:
                        click.play()
                if mx >= 600 and mx <= 850 and my >= 250 and my <= 400:
                    music = 0
                    if music == 1:
                        click.play()

            if playClick == 1:
                if mx >= 250 and mx <= 450 and my >= 150 and my <= 350:  # if click on cake 1
                    chooseCake = 1  # first cake chosen
                if mx >= 550 and mx <= 750 and my >= 150 and my <= 350:  # if click on cake 2
                    chooseCake = 2
                if mx >= 250 and mx <= 450 and my >= 450 and my <= 650:  # if click on cake 3
                    chooseCake = 3
                if mx >= 550 and mx <= 750 and my >= 450 and my <= 650:  # if click on cake 4
                    chooseCake = 4
                if mx >= 825 and mx <= 975 and my >= 600 and my <= 675 and chooseCake != 0:  # if clicked on next button and they chose a cake
                    playClick = 0
                    fillingScreen = 1
                    if music == 1:
                        click.play()
                    if chooseCake == 4:  # they chose the cake to be random
                        chooseCake = random.randint(1, 3)  # any other cake at random
                    nextHover = WHITE
            if fillingScreen == 1:
                if mx >= 100 and mx <= 300 and my >= 150 and my <= 350: # choose first filling
                    fillingChoose = 1
                if mx >= 400 and mx <= 600 and my >= 150 and my <= 350:
                    fillingChoose = 2
                if mx >= 700 and mx <= 900 and my >= 150 and my <= 350:
                    fillingChoose = 3
                if mx >= 100 and mx <= 300 and my >= 380 and my <= 580:
                    fillingChoose = 4
                if mx >= 400 and mx <= 600 and my >= 380 and my <= 580:
                    fillingChoose = 5
                if mx >= 700 and mx <= 900 and my >= 380 and my <= 580:
                    fillingChoose = 6
                if mx >= 825 and mx <= 975 and my >= 600 and my <= 675 and fillingChoose != 0:  # if clicked on next button and they chose a filling
                    fillingScreen = 0
                    frostingScreen = 1
                    if music == 1:
                        click.play()
                    if fillingChoose == 6:
                        fillingChoose = random.randint(1,6) # The 6th one is rainbow filling
                    nextHover = WHITE
            if frostingScreen == 1:
                if mx >= 100 and mx <= 300 and my >= 150 and my <= 350: # haha copied from fillings again
                    frostingChoose = 1
                if mx >= 400 and mx <= 600 and my >= 150 and my <= 350:
                    frostingChoose = 2
                if mx >= 700 and mx <= 900 and my >= 150 and my <= 350:
                    frostingChoose = 3
                if mx >= 100 and mx <= 300 and my >= 380 and my <= 580:
                    frostingChoose = 4
                if mx >= 400 and mx <= 600 and my >= 380 and my <= 580: # ha
                    frostingChoose = 5
                if mx >= 700 and mx <= 900 and my >= 380 and my <= 580:
                    frostingChoose = 6
                if mx >= 825 and mx <= 975 and my >= 600 and my <= 675 and frostingChoose != 0 and frostingChoose != 6:
                    frostingScreen = 0
                    extraScreen = 1
                    if music == 1:
                        click.play()
                    if frostingChoose == 5:
                        frostingChoose = random.randint(1,5) # 5 is rainbow
                    nextHover = WHITE
                if mx >= 825 and mx <= 975 and my >= 600 and my <= 675 and frostingChoose == 6: # if they chose none
                    frostingScreen = 0
                    finalCakeScreen = 1
            if extraScreen == 1:
                if mx >= 250 and mx <= 450 and my >= 150 and my <= 350:  # if click on extra 1
                    extraChoose = 1  # chose candle
                if mx >= 550 and mx <= 750 and my >= 150 and my <= 350:  # if click on cherry
                    extraChoose = 2
                if mx >= 250 and mx <= 450 and my >= 450 and my <= 650:  # if click on random
                    extraChoose = 3
                if mx >= 550 and mx <= 750 and my >= 450 and my <= 650:  # if click on none
                    extraChoose = 4
                if mx >= 825 and mx <= 975 and my >= 600 and my <= 675 and extraChoose != 0: # next button
                    if extraChoose == 3:
                        extraChoose = random.randint(1,3) # 3 is rainbow deco
                    extraScreen = 0
                    finalCakeScreen = 1
                    if music == 1:
                        click.play()
            if finalCakeScreen == 1:
                if mx >= 25 and mx <= 190 and my >= 600 and my <= 675:
                    print("return")
                    chooseCake = 0 # reset all
                    fillingChoose = 0
                    frostingChoose = 0
                    extraChoose = 0
                    finalCakeScreen = 0
                    mainMenuScreen = 1
                    if music == 1:
                        click.play()

    if mainMenuScreen == 1:
        menuScreen(screen)
        mousePosition = pygame.mouse.get_pos()  # get mouse position
        if playRect.collidepoint(mousePosition):  # if the mouse is placed on the play
            playHover = PINKHOVER
        else:
            playHover = WHITE
        if musicRect.collidepoint(mousePosition):
            musicHover = PINKHOVER
        else:
            musicHover = WHITE
        if cakeRect.collidepoint(mousePosition):
            cakeHover = PINKHOVER
        else:
            cakeHover = WHITE
        if noteRect.collidepoint(mousePosition):
            noteHover = PINKHOVER
        else:
            noteHover = WHITE
        if quitRect.collidepoint(mousePosition):
            quitHover = PINKHOVER
        else:
            quitHover = WHITE
    if playClick == 1:  # back buttons
        mousePosition = pygame.mouse.get_pos()  # mouse position
        if backRect.collidepoint(mousePosition):
            backHover = PINKHOVER
        else:
            backHover = WHITE
        if nextRect.collidepoint(mousePosition):  # next button hover thing
            nextHover = PINKHOVER
        else:
            nextHover = WHITE
        if chooseCake == 0:
            if cake1Rect.collidepoint(mousePosition):  # cake 1 button hover effect
                cake1Hover = PINKHOVER
            else:
                cake1Hover = WHITE
            if cake2Rect.collidepoint(mousePosition):  # second button hover effect
                cake2Hover = PINKHOVER
            else:
                cake2Hover = WHITE
            if cake3Rect.collidepoint(mousePosition):  # third cake button hover effect
                cake3Hover = PINKHOVER
            else:
                cake3Hover = WHITE
            if cake4Rect.collidepoint(mousePosition):  # fourth cake base button hover effect
                cake4Hover = PINKHOVER
            else:
                cake4Hover = WHITE
        else: # keep them able to hover if not selected
            if cake1Rect.collidepoint(mousePosition) and chooseCake != 1:
                cake1Hover = PINKHOVER
            elif chooseCake != 1:
                cake1Hover = WHITE
            if chooseCake == 1:
                cake1Hover = GRAY

            if cake2Rect.collidepoint(mousePosition) and chooseCake != 2:
                cake2Hover = PINKHOVER
            elif chooseCake != 2:
                cake2Hover = WHITE
            if chooseCake == 2:
                cake2Hover = GRAY

            if cake3Rect.collidepoint(mousePosition) and chooseCake != 3:
                cake3Hover = PINKHOVER
            elif chooseCake != 3:
                cake3Hover = WHITE
            if chooseCake == 3:
                cake3Hover = GRAY

            if cake4Rect.collidepoint(mousePosition) and chooseCake != 4:
                cake4Hover = PINKHOVER
            elif chooseCake != 4:
                cake4Hover = WHITE
            if chooseCake == 4:
                cake4Hover = GRAY
        gameScreen1(screen)
    if musicClick == 1:
        mousePosition = pygame.mouse.get_pos()  # mouse position
        if backRect.collidepoint(mousePosition):
            backHover = PINKHOVER
        else:
            backHover = WHITE

        if musicOnRect.collidepoint(mousePosition) and music == 0:
            musicOnHover = PINKHOVER
        elif music == 0:
            musicOnHover = WHITE
        if music == 1:
            musicOnHover = GRAY

        if musicOffRect.collidepoint(mousePosition) and music == 1:
            musicOffHover = PINKHOVER
        elif music == 1:
            musicOffHover = WHITE
        musicScreen(screen)
        if music == 0:
            musicOffHover = GRAY
    if cakeClick == 1:
        mousePosition = pygame.mouse.get_pos()  # mouse position
        if backRect.collidepoint(mousePosition):
            backHover = PINKHOVER
        else:
            backHover = WHITE
        cakeScreen(screen)
    if noteClick == 1:
        mousePosition = pygame.mouse.get_pos()  # mouse position
        if backRect.collidepoint(mousePosition):
            backHover = PINKHOVER
        else:
            backHover = WHITE
        noteScreen(screen)
    if fillingScreen == 1:
        mousePosition = pygame.mouse.get_pos()  # mouse position
        if nextRect.collidepoint(mousePosition):  # next button hover thing
            nextHover = PINKHOVER
        else:
            nextHover = WHITE
        if filling1Rect.collidepoint(mousePosition) and fillingChoose != 1:
            filling1Hover = PINKHOVER
        elif fillingChoose != 1: # or if not hover
            filling1Hover = LIGHTGRAY
        if fillingChoose == 1:
            filling1Hover = GRAY

        if filling2Rect.collidepoint(mousePosition) and fillingChoose != 2:
            filling2Hover = PINKHOVER
        elif fillingChoose != 2: # or if not hover
            filling2Hover = LIGHTGRAY
        if fillingChoose == 2:
            filling2Hover = GRAY

        if filling3Rect.collidepoint(mousePosition) and fillingChoose != 3:
            filling3Hover = PINKHOVER
        elif fillingChoose != 3: # normal mode
            filling3Hover = LIGHTGRAY
        if fillingChoose == 3:
            filling3Hover = GRAY

        if filling4Rect.collidepoint(mousePosition) and fillingChoose != 4:
            filling4Hover = PINKHOVER
        elif fillingChoose != 4:
            filling4Hover = LIGHTGRAY
        if fillingChoose == 4:
            filling4Hover = GRAY

        if filling5Rect.collidepoint(mousePosition) and fillingChoose != 5:
            filling5Hover = PINKHOVER
        elif fillingChoose != 5:
            filling5Hover = LIGHTGRAY
        if fillingChoose == 5:
            filling5Hover = GRAY

        if filling6Rect.collidepoint(mousePosition) and fillingChoose != 6:
            filling6Hover = PINKHOVER
        elif fillingChoose != 6:
            filling6Hover = LIGHTGRAY
        if fillingChoose == 6:
            filling6Hover = GRAY
        gameScreen2(screen)
    if frostingScreen == 1: #yes most were still copy pasted ha
        mousePosition = pygame.mouse.get_pos()  # mouse position
        if nextRect.collidepoint(mousePosition):  # next button hover thing
            nextHover = PINKHOVER
        else:
            nextHover = WHITE
        if frost1Rect.collidepoint(mousePosition) and frostingChoose != 1:
            frost1Hover = PINKHOVER
        elif frostingChoose != 1:
            frost1Hover = WHITE
        if frostingChoose == 1:
            frost1Hover = GRAY

        if frost2Rect.collidepoint(mousePosition) and frostingChoose != 2:
            frost2Hover = PINKHOVER
        elif frostingChoose != 2:
            frost2Hover = WHITE
        if frostingChoose == 2:
            frost2Hover = GRAY

        if frost3Rect.collidepoint(mousePosition) and frostingChoose != 3:
            frost3Hover = PINKHOVER
        elif frostingChoose != 3:
            frost3Hover = WHITE
        if frostingChoose == 3: #but it's gray if it is 3
            frost3Hover = GRAY

        if frost4Rect.collidepoint(mousePosition) and frostingChoose != 4:
            frost4Hover = PINKHOVER
        elif frostingChoose != 4:
            frost4Hover = WHITE
        if frostingChoose == 4:
            frost4Hover = GRAY

        if frost5Rect.collidepoint(mousePosition) and frostingChoose != 5:
            frost5Hover = PINKHOVER
        elif frostingChoose != 5:
            frost5Hover = WHITE
        if frostingChoose == 5:
            frost5Hover = GRAY

        if frost6Rect.collidepoint(mousePosition) and frostingChoose != 6:
            frost6Hover = PINKHOVER
        elif frostingChoose != 6:
            frost6Hover = WHITE
        if frostingChoose == 6:
            frost6Hover = GRAY
        gameScreen3(screen)
    if extraScreen == 1:
        mousePosition = pygame.mouse.get_pos()  # mouse position and yes quite copy pasted from playClick
        if nextRect.collidepoint(mousePosition):  # next button hover effects
            nextHover = PINKHOVER
        else:
            nextHover = WHITE
        if extra1Rect.collidepoint(mousePosition) and extraChoose != 1:
            extra1Hover = PINKHOVER
        elif extraChoose != 1:
            extra1Hover = WHITE
        if extraChoose == 1:
            extra1Hover = GRAY

        if extra2Rect.collidepoint(mousePosition) and extraChoose != 2:
            extra2Hover = PINKHOVER
        elif extraChoose != 2:
            extra2Hover = WHITE
        if extraChoose == 2:
            extra2Hover = GRAY

        if extra3Rect.collidepoint(mousePosition) and extraChoose != 3:
            extra3Hover = PINKHOVER
        elif extraChoose != 3:
            extra3Hover = WHITE
        if extraChoose == 3:
            extra3Hover = GRAY

        if extra4Rect.collidepoint(mousePosition) and extraChoose != 4:
            extra4Hover = PINKHOVER
        elif extraChoose != 4:
            extra4Hover = WHITE
        if extraChoose == 4:
            extra4Hover = GRAY
        gameScreen4(screen)
    if finalCakeScreen == 1:
        endCake(screen)
        mousePosition = pygame.mouse.get_pos()  # mouse position and yes quite copy pasted from playClick
        if backMenuRect.collidepoint(mousePosition):  # next button hover effects
            backMenuHover = PINKHOVER
        else:
            backMenuHover = WHITE
        if chooseCake == 1:
            screen.blit(redVelvetBase,(400,300))
        if chooseCake == 2:
            screen.blit(chocolateBase, (400, 300))
        if chooseCake == 3:
            screen.blit(vanillaBase, (400, 300))
        if fillingChoose == 1:
            screen.blit(chocoSwirlFilling,(400,300))
        if fillingChoose == 2:
            screen.blit(chocoBlueFilling,(400,300))
        if fillingChoose == 3:
            screen.blit(vaniMangoFilling,(400,300))
        if fillingChoose == 4:
            screen.blit(cookieCreamFilling,(400,300))
        if fillingChoose == 5:
            screen.blit(vaniStrawFilling,(400,300))
        if fillingChoose == 6:
            screen.blit(rainbowFilling,(400,300)) # only if they chose random and got 6

        if frostingChoose == 1:
            screen.blit(vaniFrost,(400,300))
        if frostingChoose == 2:
            screen.blit(chocoFrost,(400,300))
        if frostingChoose == 3:
            screen.blit(strawFrost,(400,300))
        if frostingChoose == 4:
            screen.blit(lemonFrost,(400,300))
        if frostingChoose == 5:
            screen.blit(rainbowFrost,(400,300))

        if extraChoose == 1:
            screen.blit(extraCandle,(400,300))
        if extraChoose == 2:
            screen.blit(extraCherry,(400,300))
        if extraChoose == 3:
            screen.blit(extraRainbow,(400,300))
    myClock.tick(60)  # 60 fps