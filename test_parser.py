from parser import fetch_top_ps4_games

def test_fetch_games_returns_list():
    games = fetch_top_ps4_games()
    assert isinstance(games, list)
    assert len(games) > 0 # This ensures we actually found something

def test_each_game_has_title_and_score():
    games = fetch_top_ps4_games()
    if games:
        game = games[0]
        assert "title" in game
        assert "score" in game
        assert isinstance(game["score"], int)