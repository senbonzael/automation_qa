## Проект по автоматизации тестирования UI

В этом репозитории представлен мой учебный проект по автоматизации UI-тестирования элементов, форм и сценариев, представленных в разделе Practice веб-приложения [QA Playground](https://qaplayground.com/practice). Фреймворк построен на базе Page Object Model. 

### Стек технологий
* **Язык**: Python 3.12+
* **Тест-раннер**: Pytest
* **Действия в браузере**: Selenium WebDriver
* **Отчетность**: Allure

### Тестовое покрытие
В проекте автоматизированы сценарии разной сложности:
|Уровень|Элементы|Количество тестов|
|---|---|:---:|
|Beginner|Поля ввода, кнопки, дропдауны, радиобаттоны, чекбоксы, ссылки, модальные окна|46|
|Intermediate|Формы, таблицы, диалоговые окна, дата-пикеры, вкладки и окна браузера, мультиселекты, загрузка файлов, iFrame|65|
|Advanced|Ожидания динамических элементов, drag&drop, shadow DOM, infinite scroll|26|
|**Всего**||137|

<br>
Тесты составлены на основе тест-кейсов, предложенных самой платформой в каждом разделе. Для проекта были отобраны сценарии с высоким приоритетом. Идентификаторы кейсов прописаны в Allure-заголовках проверок.

Для надежности и более точной локализации возможных ошибок в отдельных тестах добавлены промежуточные ассерты, подтверждающие что состояние интерфейса соответствует ожидаемому перед выполнением следующих шагов.

! В разделе Forms по составу тест-кейсов очевидно, что они написаны ранее для единой формы, а не для нынешней структуры с раздельными формами. Было принято осознанное решение не воспринимать это как глобальный баг и не заваливать все кейсы разом, и вместо этого адаптировать реализацию проверок под новые условия. (может это где-то в другом место написать?)


<details><summary><h4>Перечень тест-кейсов</h4></summary>

<div>
    <details><summary><h2>Beginner</h2></summary>
    <h3>Input Fields</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>INP_001</td>
            <td>Text can be typed into an input field</td>
        </tr>
        <tr>
            <td>INP_002</td>
            <td>Submitting the typed value updates the result</td>
        </tr>
        <tr>
            <td>INP_004</td>
            <td>Text is appended to existing content</td>
        </tr>
        <tr>
            <td>INP_006</td>
            <td>Current field value can be read</td>
        </tr>
        <tr>
            <td>INP_007</td>
            <td>A populated field can be cleared</td>
        </tr>
        <tr>
            <td>INP_008</td>
            <td>Disabled input rejects keyboard input</td>
        </tr>
        <tr>
            <td>INP_009</td>
            <td>Readonly input cannot be edited</td>
        </tr>
    </table>
    <h3>Buttons</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>BTN_001</td>
            <td>Button is clickable and triggers its action</td>
        </tr>
        <tr>
            <td>BTN_002</td>
            <td>Button displays the correct label text</td>
        </tr>
        <tr>
            <td>BTN_003</td>
            <td>Single click triggers the correct action</td>
        </tr>
        <tr>
            <td>BTN_004</td>
            <td>Double-click button triggers a double-click action</td>
        </tr>
        <tr>
            <td>BTN_005</td>
            <td>Right-click button opens the context action</td>
        </tr>
        <tr>
            <td>BTN_006</td>
            <td>Disabled button cannot be clicked</td>
        </tr>
        <tr>
            <td>BTN_009</td>
            <td>Button is operable via keyboard</td>
        </tr>
        <tr>
            <td>BTN_011</td>
            <td>Hover state is visually distinct</td>
        </tr>
        <tr>
            <td>BTN_012</td>
            <td>Result state resets after a page refresh</td>
        </tr>
        <tr>
            <td>BTN_013</td>
            <td>Click-and-hold completes after 1.5 seconds</td>
        </tr>
    </table>
    <h3>Dropdowns</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>DD_001</td>
            <td>Select Apple from the fruit dropdown by visible text</td>
        </tr>
        <tr>
            <td>DD_003</td>
            <td>Select India from the country dropdown by value</td>
        </tr>
        <tr>
            <td>DD_005</td>
            <td>Select the last programming language option</td>
        </tr>
        <tr>
            <td>DD_007</td>
            <td>Select multiple superheroes in a native multi-select</td>
        </tr>
        <tr>
            <td>DD_009</td>
            <td>Open the custom priority dropdown by role</td>
        </tr>
        <tr>
            <td>DD_010</td>
            <td>Choose High Priority from the custom dropdown</td>
        </tr>
        <tr>
            <td>DD_012</td>
            <td>Search city combobox filters options</td>
        </tr>
    </table>
    <h3>Radio & Checkbox</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>RC_001</td>
            <td>Verify checkbox can be checked</td>
        </tr>
        <tr>
            <td>RC_002</td>
            <td>Verify checkbox can be unchecked</td>
        </tr>
        <tr>
            <td>RC_003</td>
            <td>Verify a radio button can be selected from a group</td>
        </tr>
        <tr>
            <td>RC_004</td>
            <td>Verify only one radio in a group can be selected at a time</td>
        </tr>
        <tr>
            <td>RC_005</td>
            <td>Verify all checkboxes in a group can be checked</td>
        </tr>
        <tr>
            <td>RC_006</td>
            <td>Verify pre-checked checkbox is checked on page load</td>
        </tr>
        <tr>
            <td>RC_007</td>
            <td>Verify disabled checkbox cannot be interacted with</td>
        </tr>
        <tr>
            <td>RC_008</td>
            <td>Verify disabled radio button cannot be selected</td>
        </tr>
    </table>
    <h3>Links</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>LNK_001</td>
            <td>Verify link navigates to the correct URL on click</td>
        </tr>
        <tr>
            <td>LNK_003</td>
            <td>Verify external link opens in a new tab</td>
        </tr>
        <tr>
            <td>LNK_004</td>
            <td>Verify internal link stays in the same tab</td>
        </tr>
        <tr>
            <td>LNK_005</td>
            <td>Verify broken link returns HTTP error status</td>
        </tr>
        <tr>
            <td>LNK_013</td>
            <td>Verify anchor link updates the URL</td>
        </tr>
        <tr>
            <td>LNK_014</td>
            <td>Verify status code button displays the correct status</td>
        </tr>
    </table>
    <h3>Modal Windows</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>MDL_001</td>
            <td>Simple modal can be opened</td>
        </tr>
        <tr>
            <td>MDL_002</td>
            <td>Simple modal can be closed</td>
        </tr>
        <tr>
            <td>MDL_003</td>
            <td>Scoped modal from card can be opened</td>
        </tr>
        <tr>
            <td>MDL_004</td>
            <td>Scoped modal from card can be closed</td>
        </tr>
        <tr>
            <td>MDL_005</td>
            <td>Dynamic ID modal can be confirmed</td>
        </tr>
        <tr>
            <td>MDL_006</td>
            <td>Missing locator modal can be accepted via ARIA</td>
        </tr>
        <tr>
            <td>MDL_008</td>
            <td>Modal can be closed by clicking outside</td>
        </tr>
    </table>
    </details>
</div>

<div>
    <details><summary><h2>Intermediate</h2></summary>
    <h3>Forms</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>FRM_001</td>
            <td>Fill all required fields with valid data and submit successfully</td>
        </tr>
        <tr>
            <td>FRM_002</td>
            <td>Required field errors appear on empty submit</td>
        </tr>
        <tr>
            <td>FRM_003</td>
            <td>Invalid email format shows validation error</td>
        </tr>
        <tr>
            <td>FRM_004</td>
            <td>Invalid phone number format shows error</td>
        </tr>
        <tr>
            <td>FRM_005</td>
            <td>Password shorter than 6 characters shows validation error</td>
        </tr>
        <tr>
            <td>FRM_006</td>
            <td>Mismatched passwords show confirm password error</td>
        </tr>
        <tr>
            <td>FRM_009</td>
            <td>Reset button clears all fields</td>
        </tr>
    </table>
    <h3>Data Table</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>DT_001</td>
            <td>All 7 column headers are present and correctly labelled</td>
        </tr>
        <tr>
            <td>DT_002</td>
            <td>Table displays exactly 5 rows on page 1 (25 total across 5 pages)</td>
        </tr>
        <tr>
            <td>DT_003</td>
            <td>Row 2, Column 2 contains the book name 'Clean Code'</td>
        </tr>
        <tr>
            <td>DT_004</td>
            <td>Find the row for author 'George Orwell' and click its Edit button</td>
        </tr>
        <tr>
            <td>DT_005</td>
            <td>Table is not empty after initial page load</td>
        </tr>
        <tr>
            <td>DT_013</td>
            <td>Clicking page 2 loads the next set of rows</td>
        </tr>
        <tr>
            <td>DT_016</td>
            <td>Clicking a sortable column header sorts rows ascending then descending</td>
        </tr>
        <tr>
            <td>DT_018</td>
            <td>Add new book via the Add Book dialog and verify it appears in the table</td>
        </tr>
        <tr>
            <td>DT_020</td>
            <td>Edit a book and verify the updated values are saved</td>
        </tr>
        <tr>
            <td>DT_021</td>
            <td>Delete a book and verify the row is removed from all pages</td>
        </tr>
    </table>
    <h3>Alerts & Dialogs</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>ALD_001</td>
            <td>Dialog opens after trigger button click</td>
        </tr>
        <tr>
            <td>ALD_002</td>
            <td>Dialog heading matches expected title</td>
        </tr>
        <tr>
            <td>ALD_003</td>
            <td>Close button dismisses the info dialog</td>
        </tr>
        <tr>
            <td>ALD_005</td>
            <td>Confirm button triggers the expected action and closes dialog</td>
        </tr>
        <tr>
            <td>ALD_006</td>
            <td>Destructive confirm button located by aria-label (no data-testid)</td>
        </tr>
        <tr>
            <td>ALD_008</td>
            <td>Escape key dismisses the dialog</td>
        </tr>
        <tr>
            <td>ALD_012</td>
            <td>Correct notification targeted from repeated Dismiss buttons</td>
        </tr>
    </table>
    <h3>Date Picker</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>DP_001</td>
            <td>Verify date can be typed into a native date input</td>
        </tr>
        <tr>
            <td>DP_002</td>
            <td>Verify calendar opens on trigger click</td>
        </tr>
        <tr>
            <td>DP_003</td>
            <td>Verify a specific day can be selected from the calendar</td>
        </tr>
        <tr>
            <td>DP_006</td>
            <td>Verify date range start and end inputs accept valid dates</td>
        </tr>
        <tr>
            <td>DP_007</td>
            <td>Verify constrained input rejects dates before min</td>
        </tr>
        <tr>
            <td>DP_008</td>
            <td>Verify constrained input rejects dates after max</td>
        </tr>
    </table>
    <h3>Tabs & Windows</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>TW_001</td>
            <td>Verify clicking a link opens a new browser tab</td>
        </tr>
        <tr>
            <td>TW_002</td>
            <td>Verify new tab URL matches expected destination</td>
        </tr>
        <tr>
            <td>TW_004</td>
            <td>Verify switching back to the original tab restores context</td>
        </tr>
        <tr>
            <td>TW_005</td>
            <td>Verify closing a tab reduces the open tab count</td>
        </tr>
    </table>
    <h3>Multi-Select</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>MS_001</td>
            <td>Select a single option from a native multi-select</td>
        </tr>
        <tr>
            <td>MS_002</td>
            <td>Select multiple options simultaneously from native multi-select</td>
        </tr>
        <tr>
            <td>MS_004</td>
            <td>Deselect a specific option while keeping others selected</td>
        </tr>
        <tr>
            <td>MS_006</td>
            <td>Open custom checkbox multi-select and select an option</td>
        </tr>
        <tr>
            <td>MS_008</td>
            <td>Use Select All button to check all custom options</td>
        </tr>
        <tr>
            <td>MS_009</td>
            <td>Use Clear All button to deselect every custom option</td>
        </tr>
        <tr>
            <td>MS_010</td>
            <td>Remove a tag by clicking its close button (no data-testid on button)</td>
        </tr>
        <tr>
            <td>MS_011</td>
            <td>Filter options in searchable multi-select by typing</td>
        </tr>
        <tr>
            <td>MS_012</td>
            <td>Select a filtered option from searchable multi-select</td>
        </tr>
    </table>
    <h3>File Upload</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>FU_001</td>
            <td>Upload a single file via native file input</td>
        </tr>
        <tr>
            <td>FU_002</td>
            <td>Upload multiple files via multi-file input</td>
        </tr>
        <tr>
            <td>FU_004</td>
            <td>Assert file name displayed after selection (no testid on label)</td>
        </tr>
        <tr>
            <td>FU_006</td>
            <td>Upload invalid file type triggers error message</td>
        </tr>
        <tr>
            <td>FU_007</td>
            <td>Upload file within size limit succeeds</td>
        </tr>
        <tr>
            <td>FU_008</td>
            <td>Upload file exceeding size limit shows error (no testid on error)</td>
        </tr>
        <tr>
            <td>FU_010</td>
            <td>File input inside drop zone can be targeted directly</td>
        </tr>
        <tr>
            <td>FU_011</td>
            <td>Custom button triggers visually hidden file input</td>
        </tr>
        <tr>
            <td>FU_012</td>
            <td>Upload progress bar role is assertable via ARIA</td>
        </tr>
    </table>
    <h3>iFrames</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>IFR_001</td>
            <td>Switch into iframe by data-testid and fill a text input</td>
        </tr>
        <tr>
            <td>IFR_004</td>
            <td>Select a dropdown option inside an iframe</td>
        </tr>
        <tr>
            <td>IFR_005</td>
            <td>Check a checkbox inside an iframe using getByLabel</td>
        </tr>
        <tr>
            <td>IFR_006</td>
            <td>Submit form inside iframe and assert result text</td>
        </tr>
        <tr>
            <td>IFR_007</td>
            <td>Locate iframe by name attribute and click button inside (no testid)</td>
        </tr>
        <tr>
            <td>IFR_008</td>
            <td>Locate iframe by title and click button by visible text</td>
        </tr>
        <tr>
            <td>IFR_009</td>
            <td>Interact with a 2-level nested iframe</td>
        </tr>
        <tr>
            <td>IFR_011</td>
            <td>Wait for dynamically loaded content inside an iframe</td>
        </tr>
        <tr>
            <td>IFR_013</td>
            <td>Submit invalid form inside iframe and assert error messages</td>
        </tr>
    </table><br></details>
</div>

<div>
    <details><summary><h2>Advanced</h2></summary>
    <h3>Dynamic Waits</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>DW_001</td>
            <td>Verify waitForSelector resolves when delayed element appears</td>
        </tr>
        <tr>
            <td>DW_002</td>
            <td>Verify waitForSelector times out when element never appears</td>
        </tr>
        <tr>
            <td>DW_004</td>
            <td>Verify spinner disappears and content appears after loading</td>
        </tr>
        <tr>
            <td>DW_005</td>
            <td>Verify toast message appears and contains expected text</td>
        </tr>
        <tr>
            <td>DW_007</td>
            <td>Verify waitForFunction resolves when counter reaches target</td>
        </tr>
        <tr>
            <td>DW_008</td>
            <td>Verify disabled button becomes enabled after delay</td>
        </tr>
    </table>
    <h3>Drag & Drop</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>DD_001</td>
            <td>Drag a single item to a drop zone</td>
        </tr>
        <tr>
            <td>DD_003</td>
            <td>Drag card-2 to zone-b (scoped zone locator)</td>
        </tr>
        <tr>
            <td>DD_004</td>
            <td>Drop three cards each into their matching zone</td>
        </tr>
        <tr>
            <td>DD_006</td>
            <td>Reorder sortable list: move item-3 above item-1</td>
        </tr>
        <tr>
            <td>DD_008</td>
            <td>Move task-2 from Todo column to Done column (kanban)</td>
        </tr>
        <tr>
            <td>DD_010</td>
            <td>Drop matching shape into correct type-restricted zone</td>
        </tr>
        <tr>
            <td>DD_011</td>
            <td>Drop wrong shape into type-restricted zone & assert rejection</td>
        </tr>
        <tr>
            <td>DD_012</td>
            <td>Locate un-testid'd board card via aria-label (challenge board)</td>
        </tr>
    </table>
    <h3>Shadow DOM</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>SD_001</td>
            <td>Click button inside basic open shadow root</td>
        </tr>
        <tr>
            <td>SD_002</td>
            <td>Assert element inside shadow DOM by data-testid</td>
        </tr>
        <tr>
            <td>SD_004</td>
            <td>Scope to correct shadow host by data-host-id</td>
        </tr>
        <tr>
            <td>SD_005</td>
            <td>Distinguish between multiple shadow hosts with same testid</td>
        </tr>
        <tr>
            <td>SD_008</td>
            <td>Nested shadow DOM — Selenium</td>
        </tr>
        <tr>
            <td>SD_009</td>
            <td>Fill form input inside shadow DOM — getByLabel (no testid on input)</td>
        </tr>
        <tr>
            <td>SD_011</td>
            <td>Submit form inside shadow DOM and assert result</td>
        </tr>
        <tr>
            <td>SD_012</td>
            <td>Wait for dynamic content inside shadow DOM</td>
        </tr>
        <tr>
            <td>SD_013</td>
            <td>page.evaluate() to click button with no stable attributes</td>
        </tr>
    </table>
    <h3>Infinite Scroll</h3>
    <table>
        <tr>
            <th>ID</th>
            <th>Scenario</th>
        </tr>
        <tr>
            <td>SCR_001</td>
            <td>Simple list appends items when scrolled to bottom</td>
        </tr>
        <tr>
            <td>SCR_003</td>
            <td>Scroll to dynamic target</td>
        </tr>
        <tr>
            <td>SCR_004</td>
            <td>Virtualized DOM removes off-screen items</td>
        </tr>
        <tr>
            <td>SCR_005</td>
            <td>Manual Load More button appears</td>
        </tr>
    </table></details>
</div><br>

</details>

### Структура проекта
<pre><code>
automation_qa/
|
├── data/          # Модели данных
├── fixtures/      # Фикстуры
├── generator/     # Генераторы тестовых данных
├── locators/      # Локаторы
├── pages/         # Классы страниц
├── resources/     # Файлы, используемые в тестах
├── tests/         # Тесты
|
├── config.py      # Конфигурация проекта
├── conftest.py    # Общие фикстуры
├── pytest.ini     
└── requirements.txt
</code></pre>

### Применённые подходы

Page Object Model (POM) — разделение логики взаимодействия со страницами, локаторов и тестовых сценариев.
Хотелось бы что-то про API страницы еще написать. Я очень хорошо с этим справилась. Надо бы отметить?

Явные ожидания — синхронизация тестов с динамическими элементами страницы.

Фикстуры pytest — инициализация браузера и подготовка тестового окружения. У меня не просто инициализация браузера, а еще и создание объекта страницы? или 
это не надо писать? или это и есть тестовое окружение? тиестовые данные и файлы

Параметризация — проверка сценариев с различными входными данными. и не только, есть пара сйценариев, где благодаря параметризации проверяются разные кнопки одним тестом

Генерация тестовых данных — использование Faker для создания случайных данных.

Allure — структурированные отчёты с прикреплением скриншотов при падении тестов.

Shadow DOM, iframe - про них разве надо что-то писать?
и мне кажется, что-то еще не учтено, о чем я хотела бы рассказать...

Ну и еще будет инструвкция по запуску. просмотри мой репозиторий еще раз.. мождет я о чем-то еще забыла написать в ридми? или хватит?


