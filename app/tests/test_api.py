import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "OK"}

def test_get_all_movies():
    response = client.get("/movies/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    first_movie = data[0]
    assert "id" in first_movie
    assert "title" in first_movie
    assert "release_year" in first_movie
    assert "director_name" in first_movie

def test_filter_movies_by_year():
    response = client.get("/movies/?release_year=2023")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    for m in data:
        assert m["release_year"] == 2023

def test_filter_movies_by_director():
    response = client.get("/movies/?director=Nolan")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    for m in data:
        assert "Nolan" in m["director_name"]

def test_filter_movies_by_genre():
    response = client.get("/movies/?genre=Drama")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_filter_movies_by_actor():
    response = client.get("/movies/?actor=Cillian")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_search_movies():
    response = client.get("/movies/?search=Oppenheimer")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]["title"] == "Oppenheimer"

    response_genre = client.get("/movies/?search=Drama")
    assert response_genre.status_code == 200
    assert isinstance(response_genre.json(), list)

    response_actor = client.get("/movies/?search=Cillian")
    assert response_actor.status_code == 200
    assert isinstance(response_actor.json(), list)
    assert len(response_actor.json()) > 0

def test_get_all_actors():
    response = client.get("/actor/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]

def test_filter_actors_by_movie():
    response = client.get("/actor/?movie=Oppenheimer")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_filter_actors_by_genre():
    response = client.get("/actor/?genre=Drama")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_genres():
    response = client.get("/movies/genres")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "Drama" in data
