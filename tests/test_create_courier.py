from data import *
import pytest
from api import Api
import allure

class TestCreateCourier:

    @allure.title('Проверка создания клиента')
    @allure.description('запрос возвращает {"ok":true}')
    def test_register_courier_return_ok(self, courier):
        login, password, courier_id, response = courier 
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title('Проверка ошибки при создании пользователя с существующим логином')
    def test_register_two_identical_couriers(self, courier):
        login, password, courier_id, _ = courier
        duplicate_data = {
            "login": login, 
            "password": "newpass123", 
            "firstName": "TestTestovich"}
        _, response = Api.register_new_courier_and_return_login_password(duplicate_data)
        assert response.status_code == 409 and response.json()['message'] == ErrorText.RegistrationErrorText.LOGIN_USED_ERROR_TEXT


    @pytest.mark.parametrize("invalid_data", [registration_data_without_login(), registration_data_without_password()])
    @allure.title('Проверка ошибки при незаполненным обязательном поле')
    def test_register_courier_without_mandatory_info_returns_400(self, invalid_data):
        _, reg_response = Api.register_new_courier_and_return_login_password(invalid_data)
        assert reg_response.status_code == 400 and "message" in reg_response.json() and reg_response.json()["message"] == ErrorText.RegistrationErrorText.NOT_ENOUGH_DATA_TO_REG_ERROR_TEXT