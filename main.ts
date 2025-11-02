let Time = 0
input.onButtonPressed(Button.A, function () {
    Time = 5
})
basic.forever(function () {
    basic.showNumber(Time)
    if (Time > 0) {
        basic.pause(1000)
        Time += -1
    }
    if (Time == 0) {
        music.setVolume(255)
        music._playDefaultBackground(music.builtInPlayableMelody(Melodies.Dadadadum), music.PlaybackMode.UntilDone)
        basic.showString("Off")
    }
})
