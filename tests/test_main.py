from src import main

def test_main_runs(capsys):
    main.main()
    captured = capsys.readouterr()
    assert "股票工具" in captured.out
