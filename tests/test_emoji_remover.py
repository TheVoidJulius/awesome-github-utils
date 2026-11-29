from emoji_remover import remove_emojis

def test_strip_emojis():
    assert remove_emojis("Hello 👋 World 🌍!") == "Hello  World !"
