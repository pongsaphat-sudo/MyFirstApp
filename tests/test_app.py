# tests/test_app.py - Bitcoin Price Tracker Tests
# Task: อี E - ตรวจสอบว่าโค้ดไม่มี Bug

import pytest
from app.app import get_btc_price, app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestBTCPrice:
    """ทดสอบการดึงราคา Bitcoin"""

    def test_get_btc_price_returns_dict(self):
        """ตรวจสอบว่า get_btc_price คืนค่าเป็น dict"""
        result = get_btc_price()
        assert isinstance(result, dict)

    def test_get_btc_price_has_required_keys(self):
        """ตรวจสอบว่ามี keys ที่จำเป็น"""
        result = get_btc_price()
        assert "symbol" in result
        assert "price" in result
        assert "status" in result

    def test_get_btc_price_symbol_is_btcusdt(self):
        """ตรวจสอบว่า symbol เป็น BTCUSDT"""
        result = get_btc_price()
        assert result["symbol"] == "BTCUSDT"


class TestAPI:
    """ทดสอบ API endpoints"""

    def test_api_returns_json(self, client):
        """ตรวจสอบว่า /api/btc-price คืน JSON"""
        response = client.get("/api/btc-price")
        assert response.status_code == 200
        assert response.is_json

    def test_index_returns_html(self, client):
        """ตรวจสอบว่า / คืน HTML"""
        response = client.get("/")
        assert response.status_code == 200
        assert b"<!DOCTYPE html>" in response.data or b"<html" in response.data
