# automation_qa

About the project — учебный проект автоматизации тестирования QAPractice.



Tech stack — Python, Selenium, pytest, Allure.



Project structure — коротко, без перечисления каждого файла.



Implemented scenarios — основные функциональные области.



Key approaches — POM, fixtures, explicit waits, parametrization, Faker, Shadow DOM, iframe, Allure.



Setup — установка зависимостей.



Run tests — команды запуска.



Allure report — как сформировать и посмотреть отчёт.



Limitations / project context — учебный проект, сайт для тестирования, особенности среды.

The test scenarios were based on the test cases provided on the QAPractice website. High-priority cases were selected and automated using Python, Selenium and pytest.

в некоторых кейсах были добавлены промежуточяные ассерты по моему усмотрению, которые подтверждают корректность предусловий для следующих шагов. они делают сценарий надёжнее и помогают точнее локализовать дефект.

Если у сайта есть идентификаторы тест-кейсов, можно добавить их в таблицу. Это даст прослеживаемость: исходное требование → автоматизированный тест.

добавить пояснение, что ID соответствуют тест-кейсам QAPractice.