# Автоматизация UI-тестирования QA Playground

Учебный проект по автоматизации UI-тестирования раздела [Practice](https://qaplayground.com/practice) веб-приложения QA Playground.

Фреймворк построен на Page Object Model. Методы страниц названы по действиям пользователя, поэтому тесты читаются как последовательность понятных шагов и не требуют знания Selenium.

## Стек технологий

- **Язык:** Python 3.12+
- **Тест-раннер:** pytest
- **Взаимодействие с браузером:** Selenium WebDriver
- **Отчетность:** Allure Report

## Тестовое покрытие

| Уровень | Элементы | Количество тестов | С учетом параметризации |
|---|---|:---:|:---:|
| Beginner | Поля ввода, кнопки, дропдауны, радиобаттоны, чекбоксы, ссылки, модальные окна | 46 | 54 |
| Intermediate | Формы, таблицы, диалоговые окна, дата-пикеры, вкладки и окна браузера, мультиселекты, загрузка файлов, iframe | 65 | 70 |
| Advanced | Ожидания динамических элементов, drag&drop, shadow DOM, infinite scroll | 26 | 30 |
| **Всего** | | **137** | **154** |


Тесты написаны по тест-кейсам, которые предложены на самом сайте в каждом разделе. Для проекта были отобраны в основном сценарии с высоким приоритетом. Идентификаторы кейсов указаны в Allure-заголовках проверок. Моя часть работы: архитектура фреймворка, реализация автоматизации и адаптация проверок под актуальное состояние страниц.

В отдельных тестах добавлены промежуточные ассерты, подтверждающие, что состояние интерфейса соответствует ожидаемому перед выполнением следующих шагов. Это делает тесты надежнее и помогает точнее локализовать возможные ошибки.

<details>
<summary><b>Полный перечень автоматизированных тест-кейсов</b></summary>

### Beginner

**Input Fields**

| ID | Scenario |
|---|---|
| INP_001 | Text can be typed into an input field |
| INP_002 | Submitting the typed value updates the result |
| INP_004 | Text is appended to existing content |
| INP_006 | Current field value can be read |
| INP_007 | A populated field can be cleared |
| INP_008 | Disabled input rejects keyboard input |
| INP_009 | Readonly input cannot be edited |

**Buttons**

| ID | Scenario |
|---|---|
| BTN_001 | Button is clickable and triggers its action |
| BTN_002 | Button displays the correct label text |
| BTN_003 | Single click triggers the correct action |
| BTN_004 | Double-click button triggers a double-click action |
| BTN_005 | Right-click button opens the context action |
| BTN_006 | Disabled button cannot be clicked |
| BTN_009 | Button is operable via keyboard |
| BTN_011 | Hover state is visually distinct |
| BTN_012 | Result state resets after a page refresh |
| BTN_013 | Click-and-hold completes after 1.5 seconds |

**Dropdowns**

| ID | Scenario |
|---|---|
| DD_001 | Select Apple from the fruit dropdown by visible text |
| DD_003 | Select India from the country dropdown by value |
| DD_005 | Select the last programming language option |
| DD_007 | Select multiple superheroes in a native multi-select |
| DD_009 | Open the custom priority dropdown by role |
| DD_010 | Choose High Priority from the custom dropdown |
| DD_012 | Search city combobox filters options |

**Radio & Checkbox**

| ID | Scenario |
|---|---|
| RC_001 | Verify checkbox can be checked |
| RC_002 | Verify checkbox can be unchecked |
| RC_003 | Verify a radio button can be selected from a group |
| RC_004 | Verify only one radio in a group can be selected at a time |
| RC_005 | Verify all checkboxes in a group can be checked |
| RC_006 | Verify pre-checked checkbox is checked on page load |
| RC_007 | Verify disabled checkbox cannot be interacted with |
| RC_008 | Verify disabled radio button cannot be selected |

**Links**

| ID | Scenario |
|---|---|
| LNK_001 | Verify link navigates to the correct URL on click |
| LNK_003 | Verify external link opens in a new tab |
| LNK_004 | Verify internal link stays in the same tab |
| LNK_005 | Verify broken link returns HTTP error status |
| LNK_013 | Verify anchor link updates the URL |
| LNK_014 | Verify status code button displays the correct status |

**Modal Windows**

| ID | Scenario |
|---|---|
| MDL_001 | Simple modal can be opened |
| MDL_002 | Simple modal can be closed |
| MDL_003 | Scoped modal from card can be opened |
| MDL_004 | Scoped modal from card can be closed |
| MDL_005 | Dynamic ID modal can be confirmed |
| MDL_006 | Missing locator modal can be accepted via ARIA |
| MDL_008 | Modal can be closed by clicking outside |

### Intermediate

**Forms**

| ID | Scenario |
|---|---|
| FRM_001 | Fill all required fields with valid data and submit successfully |
| FRM_002 | Required field errors appear on empty submit |
| FRM_003 | Invalid email format shows validation error |
| FRM_004 | Invalid phone number format shows error |
| FRM_005 | Password shorter than 6 characters shows validation error |
| FRM_006 | Mismatched passwords show confirm password error |
| FRM_009 | Reset button clears all fields |

**Data Table**

| ID | Scenario |
|---|---|
| DT_001 | All 7 column headers are present and correctly labelled |
| DT_002 | Table displays exactly 5 rows on page 1 (25 total across 5 pages) |
| DT_003 | Row 2, Column 2 contains the book name 'Clean Code' |
| DT_004 | Find the row for author 'George Orwell' and click its Edit button |
| DT_005 | Table is not empty after initial page load |
| DT_013 | Clicking page 2 loads the next set of rows |
| DT_016 | Clicking a sortable column header sorts rows ascending then descending |
| DT_018 | Add new book via the Add Book dialog and verify it appears in the table |
| DT_020 | Edit a book and verify the updated values are saved |
| DT_021 | Delete a book and verify the row is removed from all pages |

**Alerts & Dialogs**

| ID | Scenario |
|---|---|
| ALD_001 | Dialog opens after trigger button click |
| ALD_002 | Dialog heading matches expected title |
| ALD_003 | Close button dismisses the info dialog |
| ALD_005 | Confirm button triggers the expected action and closes dialog |
| ALD_006 | Destructive confirm button located by aria-label (no data-testid) |
| ALD_008 | Escape key dismisses the dialog |
| ALD_012 | Correct notification targeted from repeated Dismiss buttons |

**Date Picker**

| ID | Scenario |
|---|---|
| DP_001 | Verify date can be typed into a native date input |
| DP_002 | Verify calendar opens on trigger click |
| DP_003 | Verify a specific day can be selected from the calendar |
| DP_006 | Verify date range start and end inputs accept valid dates |
| DP_007 | Verify constrained input rejects dates before min |
| DP_008 | Verify constrained input rejects dates after max |

**Tabs & Windows**

| ID | Scenario |
|---|---|
| TW_001 | Verify clicking a link opens a new browser tab |
| TW_002 | Verify new tab URL matches expected destination |
| TW_004 | Verify switching back to the original tab restores context |
| TW_005 | Verify closing a tab reduces the open tab count |

**Multi-Select**

| ID | Scenario |
|---|---|
| MS_001 | Select a single option from a native multi-select |
| MS_002 | Select multiple options simultaneously from native multi-select |
| MS_004 | Deselect a specific option while keeping others selected |
| MS_006 | Open custom checkbox multi-select and select an option |
| MS_008 | Use Select All button to check all custom options |
| MS_009 | Use Clear All button to deselect every custom option |
| MS_010 | Remove a tag by clicking its close button (no data-testid on button) |
| MS_011 | Filter options in searchable multi-select by typing |
| MS_012 | Select a filtered option from searchable multi-select |

**File Upload**

| ID | Scenario |
|---|---|
| FU_001 | Upload a single file via native file input |
| FU_002 | Upload multiple files via multi-file input |
| FU_004 | Assert file name displayed after selection (no testid on label) |
| FU_006 | Upload invalid file type triggers error message |
| FU_007 | Upload file within size limit succeeds |
| FU_008 | Upload file exceeding size limit shows error (no testid on error) |
| FU_010 | File input inside drop zone can be targeted directly |
| FU_011 | Custom button triggers visually hidden file input |
| FU_012 | Upload progress bar role is assertable via ARIA |

**iFrames**

| ID | Scenario |
|---|---|
| IFR_001 | Switch into iframe by data-testid and fill a text input |
| IFR_004 | Select a dropdown option inside an iframe |
| IFR_005 | Check a checkbox inside an iframe using getByLabel |
| IFR_006 | Submit form inside iframe and assert result text |
| IFR_007 | Locate iframe by name attribute and click button inside (no testid) |
| IFR_008 | Locate iframe by title and click button by visible text |
| IFR_009 | Interact with a 2-level nested iframe |
| IFR_011 | Wait for dynamically loaded content inside an iframe |
| IFR_013 | Submit invalid form inside iframe and assert error messages |

### Advanced

**Dynamic Waits**

| ID | Scenario |
|---|---|
| DW_001 | Verify waitForSelector resolves when delayed element appears |
| DW_002 | Verify waitForSelector times out when element never appears |
| DW_004 | Verify spinner disappears and content appears after loading |
| DW_005 | Verify toast message appears and contains expected text |
| DW_007 | Verify waitForFunction resolves when counter reaches target |
| DW_008 | Verify disabled button becomes enabled after delay |

**Drag & Drop**

| ID | Scenario |
|---|---|
| DD_001 | Drag a single item to a drop zone |
| DD_003 | Drag card-2 to zone-b (scoped zone locator) |
| DD_004 | Drop three cards each into their matching zone |
| DD_006 | Reorder sortable list: move item-3 above item-1 |
| DD_008 | Move task-2 from Todo column to Done column (kanban) |
| DD_010 | Drop matching shape into correct type-restricted zone |
| DD_011 | Drop wrong shape into type-restricted zone & assert rejection |
| DD_012 | Locate un-testid'd board card via aria-label (challenge board) |

**Shadow DOM**

| ID | Scenario |
|---|---|
| SD_001 | Click button inside basic open shadow root |
| SD_002 | Assert element inside shadow DOM by data-testid |
| SD_004 | Scope to correct shadow host by data-host-id |
| SD_005 | Distinguish between multiple shadow hosts with same testid |
| SD_008 | Nested shadow DOM — Selenium |
| SD_009 | Fill form input inside shadow DOM — getByLabel (no testid on input) |
| SD_011 | Submit form inside shadow DOM and assert result |
| SD_012 | Wait for dynamic content inside shadow DOM |
| SD_013 | page.evaluate() to click button with no stable attributes |

**Infinite Scroll**

| ID | Scenario |
|---|---|
| SCR_001 | Simple list appends items when scrolled to bottom |
| SCR_003 | Scroll to dynamic target |
| SCR_004 | Virtualized DOM removes off-screen items |
| SCR_005 | Manual Load More button appears |

</details>

## Структура проекта

```text
automation_qa/
├── data/          # Модели данных 
├── fixtures/      # Фикстуры: страницы, данные, файлы
├── generator/     # Генераторы тестовых данных
├── locators/      # Локаторы элементов
├── pages/         # Классы страниц
├── resources/     # Файлы для тестов загрузки
├── tests/         # Тесты по уровням сложности
├── config.py      # Конфигурация проекта
├── conftest.py    # Общие фикстуры
├── pytest.ini
└── requirements.txt
```

## Технические решения

**Читаемые тесты.** Локаторы, действия на странице и проверки разделены: локаторы лежат в `locators/`, методы работы со страницей в `pages/`, а ассерты только в `tests/`. Фрагмент теста (сокращенно):

```python
@allure.title('INP_001, INP_002: Movie name can be entered and submitted')
@pytest.mark.parametrize('movie', ('Interstellar', 'The Matrix'))
def test_type_into_field(self, input_page, movie):
    input_page.enter_movie_name(movie)
    assert input_page.movie_field_value == movie

    input_page.click_submit()
    assert movie in input_page.movie_result_message
```

**Явные ожидания.** В базовом классе `BasePage` собраны собственные обертки над `WebDriverWait` (видимость, кликабельность и другие условия) с понятными сообщениями об ошибках, которые описывают, какой элемент и в каком состоянии ожидался. Ожидания работают и для элементов внутри shadow DOM, поэтому такие тесты не падают из-за задержек отрисовки и так же предсказуемы, как тесты с обычными элементами.

**Фикстуры pytest.** Фикстура `driver` запускает Chrome и гарантированно закрывает его после теста. Фикстуры страниц создают page object и сразу открывают страницу. Отдельные фикстуры готовят тестовые данные и временные файлы.

**Параметризация.** Один тест проверяет несколько наборов данных, в части сценариев одним параметризованным тестом проверяются несколько похожих элементов.

**Генерация тестовых данных.** Faker и dataclass-модели создают случайные, но валидные данные для каждого запуска.

**HTTP-проверки.** Для сценария с битой ссылкой статус ответа проверяется отдельным запросом через `requests`, а не только на уровне интерфейса.

**Allure.** Иерархия feature/story, шаги `@allure.step` в методах страниц, ID кейсов в заголовках, скриншот, прикрепляемый к отчету при падении теста.

## Допущения и замечания к тест-кейсам

Уровни сложности (Beginner, Intermediate, Advanced) предложены самой платформой. Некоторые тест-кейсы с высоким приоритетом проигнорированы: они проверяют не поведение страницы, а работу самого Selenium.

Судя по составу тест-кейсов раздела Forms, кейсы были написаны для единой формы, тогда как на текущей странице формы разделены. Я не стала считать это дефектом приложения и адаптировала проверки под актуальную структуру страницы.

## Запуск тестов

**Требования:** Python 3.12+, Google Chrome, Allure (для просмотра отчета).

```bash
git clone https://github.com/senbonzael/automation_qa.git
cd automation_qa

python -m venv venv
source venv/bin/activate      # для Linux/macOS
.\venv\Scripts\Activate.ps1   # для Windows
pip install -r requirements.txt

pytest --alluredir=allure-results
allure serve allure-results
```

Запустить только часть тестов:

```bash
# Уровень beginner
pytest tests/test_beginner_elements.py --alluredir=allure-results --clean-alluredir

# Уровень beginner раздел Input 
pytest tests/test_beginner_elements.py -k TestInput --alluredir=allure-results --clean-alluredir

```

Браузер запускается в headless-режиме. Чтобы наблюдать за тестами, закомментируйте строку с `--headless` в `conftest.py`.
