from shop.orders import place_order


def test_order_logs_info(caplog):
    stock = {"Kaffee": 12}
    assert place_order("Kaffee", 2, stock)
    assert stock == {"Kaffee": 10}
    assert [record.levelname for record in caplog.records] == ["INFO"]
    assert caplog.records[0].message == "2 x Kaffee bestellt"
