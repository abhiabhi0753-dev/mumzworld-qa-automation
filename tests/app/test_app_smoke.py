def test_app_launches(mobile_driver):
    assert mobile_driver.current_package == "com.mumzworld.android"