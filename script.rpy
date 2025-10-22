define Q = Character("Quency", color="#00ACE6")
define Player = Character("Investigador", color="#BECC41")

label start:
    scene circo
    "Do you like MCR?"
    "The alt pop-punk band from New Jersey"
    "With members Gerard, Mikey, Frank and Ray?"

    show quency_neutro

    Q "Yea"
    Q "MCR isn't emo"
    Q "It was formed in 2001"
    Q "And they debuted in 2002 with Bullets"
    Player "One of my favourite songs is Dead"

    Player "And if your heart stops beating, I'll be here wondering"

    hide quency_neutro
    show quency_thinking

    Q "Did you get what you deserve?"

    call interrogatorio

    Player "Did you get what you deserve?"
    jump capitulo2

label interrogatorio:
    menu:
        "The end, and if your life won't wait":
            call pregunta1
            jump interrogatorio

        "The ending of your life":
            call pregunta2
            jump interrogatorio

        "I don't know the words":
            return

label pregunta1:
    Q "That's not how the words go"

    Player "Oh"
    return

label pregunta2:
    Q "And if you get to heaven"

    Player "I'll be here waiting, babe"
    return

label pregunta3:
    Q "oh. I though this was your favourite song"

    Player "Not really, It's the only MCR song that I thought of that had call and response."
    return

label capitulo2:
    Player "The end, and if your life won't wait"