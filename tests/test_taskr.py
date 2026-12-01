import taskr


def test_main_prints_greeting(capsys):
    taskr.main()
    assert capsys.readouterr().out == "Hello from taskr!\n"
