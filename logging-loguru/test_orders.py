from shop.orders import place_order


def test_out_of_stock_logs_warning(caplog):
    assert not place_order("Tee", 1, {"Tee": 0})
    assert "Nicht lieferbar: 1 x Tee, 0 da" in caplog.text
