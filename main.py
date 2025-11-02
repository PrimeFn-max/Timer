Time = 0

def on_button_pressed_a():
    global Time
    Time = 5
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_forever():
    global Time
    basic.show_number(Time)
    if Time > 0:
        basic.pause(1000)
        Time += -1
    if Time == 0:
        music.set_volume(255)
        music._play_default_background(music.built_in_playable_melody(Melodies.DADADADUM),
            music.PlaybackMode.UNTIL_DONE)
        basic.show_string("Off")
basic.forever(on_forever)
