import sys
import os
# Add the website directory to path, not the parent directory
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'website'))

import pytest
from app import app
from data import items_db, users_db

@pytest.fixture
def client():
    """Test client for Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    """Test if home page loads"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'IT Asset Management' in response.data

def test_add_item_page(client):
    """Test if add item page loads"""
    response = client.get('/add_item')
    assert response.status_code == 200
    assert b'Add New Item' in response.data