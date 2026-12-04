# Pioneer Clicker, Step 5: Prices That Grow (the Finished Game)
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 4.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
pygame.mixer.music.load("soulfuljamtracks-classical-background-music-483075.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)
turkey_sound = pygame.mixer.Sound("u_xg7ssi08yr-turkey-gobble-and-squawk-411753 (1).mp3")
cow_sound = pygame.mixer.Sound("u_jd81cxyq22-cow-mooing-343423 (1).mp3")
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pioneer Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
clock = pygame.time.Clock()                    # Controls how fast the loop runs
background_img = pygame.image.load("download.jpg")
background_img = pygame.transform.scale(background_img, screen.get_size())

# Load and resize Pete and the cookie to the same size so they can swap.
pete_img = pygame.image.load("pete.png")
cookie_img = pygame.image.load("cookie.png")
logo_img = pygame.image.load("Store.png")
turkey_img = pygame.image.load("—Pngtree—funny turkey thanksgiving clipart for_17420731.png")
cow_img = pygame.image.load("Cow PNG.jpg")
pete_img = pygame.transform.scale(pete_img, (300, 261))
cookie_img = pygame.transform.scale(cookie_img, (300, 261))
turkey_img = pygame.transform.scale(turkey_img, (130, 130))
cow_img = pygame.transform.scale(cow_img, (130, 86))

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = pete_img.get_rect(topleft=(150, 30))      # Pete sits near the top
logo_rect = logo_img.get_rect(topleft=(180, 540))     # Logo sits below the text
turkey_rect = turkey_img.get_rect(topleft=(10, 550))
cow_rect = cow_img.get_rect(topleft=(10, 10))

# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 1       # Points Per Click, how much each click is worth
cost = 100    # How much the next upgrade costs
show_cookie = False

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN:
            previous_ppc = ppc
            if score >= 350 and turkey_rect.collidepoint(event.pos):
                score = 0
                ppc = ppc + 15
                turkey_sound.play()

            if score >= 1000 and cow_rect.collidepoint(event.pos):
                score = 0
                ppc = ppc * 2
                cow_sound.play()

            # Did the player click on Pete?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(event.pos):
                score = score + ppc          # Reward the player with ppc points

            # Did the player click on the logo AND have enough score to afford it?
            if logo_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost         # Pay the cost
                ppc = ppc + 1                # Each click is now worth one more point
                cost = int(cost * 1.5)       # NEW: next upgrade costs 50 percent more

            if ppc > previous_ppc:
                show_cookie = not show_cookie

    # --- Draw everything to the screen ---
    screen.blit(background_img, (0, 0))

    # blit means "paste this image onto the screen at this position".
    screen.blit(cookie_img if show_cookie else pete_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 410))
    screen.blit(font.render(f"Upgrade: {cost}", True, (0, 0, 0)), (200, 460))

    # Only show the logo (the upgrade button) when the player can afford it.
    if score >= cost:                                               # NEW
        screen.blit(logo_img, logo_rect)                            # CHANGED: indented

    if score >= 350:
        screen.blit(turkey_img, turkey_rect)

    if score >= 1000:
        screen.blit(cow_img, cow_rect)

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 5 -----