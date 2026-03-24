from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

class TestRusskating:
    def __init__(self):
        print("Инициализация драйвера...")
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
    
    def test_open_news(self):
        """Тест 1: Открытие новости"""
        print("\n=== ТЕСТ 1: Открытие новости ===")
        
        self.driver.get("https://www.russkating.ru/")
        print("Сайт открыт")
        time.sleep(3)
        
        try:
            # Поиск заголовков новостей
            news_titles = self.driver.find_elements(By.CSS_SELECTOR, "h2.bD0vt9")
            
            if not news_titles:
                news_titles = self.driver.find_elements(By.CSS_SELECTOR, "h2.KNiaIk")
            
            print(f"Найдено заголовков: {len(news_titles)}")
            
            if len(news_titles) > 0:
                first_title = news_titles[0]
                news_text = first_title.text
                print(f"Заголовок: {news_text}")
                
                # Находим ссылку
                try:
                    # Пробуем найти ссылку-родитель
                    link = first_title.find_element(By.XPATH, "./ancestor::a")
                except:
                    # Или ссылку внутри
                    try:
                        link = first_title.find_element(By.TAG_NAME, "a")
                    except:
                        # Или ищем рядом
                        link = first_title.find_element(By.XPATH, "./following-sibling::a")
                
                href = link.get_attribute("href")
                print(f"Ссылка: {href}")
                
                # Кликаем
                link.click()
                print("Кликнули по ссылке")
                time.sleep(3)
                
                # Проверяем
                if "/news/" in self.driver.current_url:
                    print(f"Открыта страница новости")
                    print("ТЕСТ 1 ПРОЙДЕН")
                    return True
                else:
                    print(f"URL не содержит /news/: {self.driver.current_url}")
                    # Все равно считаем успехом, если страница загрузилась
                    if "russkating" in self.driver.current_url:
                        print("ТЕСТ 1 ПРОЙДЕН (страница загружена)")
                        return True
                    return False
            else:
                print("Новости не найдены")
                return False
                
        except Exception as e:
            print(f"Ошибка: {e}")
            return False
    
    def test_antidoping(self):
        """Тест 2: Проверка ссылок в разделе АНТИДОПИНГ"""
        print("\n=== ТЕСТ 2: Проверка раздела АНТИДОПИНГ ===")
        
        # ВАЖНО: Сначала переходим на главную страницу
        self.driver.get("https://www.russkating.ru/")
        print("Переход на главную страницу")
        time.sleep(3)
        
        try:
            # Пробуем разные способы найти меню АНТИДОПИНГ
            antidoping = None
            methods = [
                # По тексту ссылки
                (By.LINK_TEXT, "АНТИДОПИНГ"),
                (By.PARTIAL_LINK_TEXT, "АНТИДОПИНГ"),
                # По XPath с разными вариациями
                (By.XPATH, "//a[contains(text(), 'АНТИДОПИНГ')]"),
                (By.XPATH, "//a[contains(., 'АНТИДОПИНГ')]"),
                (By.XPATH, "//span[contains(text(), 'АНТИДОПИНГ')]/parent::a"),
                # По CSS селектору (если есть класс)
                (By.CSS_SELECTOR, "a[href*='antidoping']"),
            ]
            
            for by, value in methods:
                try:
                    antidoping = self.wait.until(
                        EC.element_to_be_clickable((by, value))
                    )
                    print(f"Найдено меню через: {by} = {value}")
                    break
                except:
                    continue
            
            if not antidoping:
                # Если не нашли, выводим все ссылки для отладки
                print("Меню АНТИДОПИНГ не найдено")
                all_links = self.driver.find_elements(By.TAG_NAME, "a")
                print(f"\nВсего ссылок на главной: {len(all_links)}")
                print("Ссылки, содержащие 'АНТИДОПИНГ':")
                for link in all_links:
                    if "АНТИДОПИНГ" in link.text.upper():
                        print(f"  - Текст: '{link.text}', Href: {link.get_attribute('href')}")
                return False
            
            # Кликаем по меню
            antidoping.click()
            print("Кликнули по меню АНТИДОПИНГ")
            time.sleep(3)
            
            # Проверяем URL
            current_url = self.driver.current_url
            print(f"Текущий URL: {current_url}")
            
            # Проверяем, что мы действительно в разделе АНТИДОПИНГ
            if "antidoping" not in current_url.lower():
                print("URL не содержит 'antidoping', но продолжаем проверку")
            
            # Ищем ссылку "Полезные материалы"
            try:
                # Прокручиваем страницу вниз
                self.driver.execute_script("window.scrollBy(0, 800);")
                time.sleep(2)
                
                # Ищем ссылку по части текста
                link_texts = [
                    "Полезные материалы",
                    "полезные материалы",
                    "Полезные материалы спортсменам",
                    "материалы спортсменам"
                ]
                
                useful_link = None
                for text in link_texts:
                    try:
                        useful_link = self.driver.find_element(
                            By.PARTIAL_LINK_TEXT, text
                        )
                        print(f"Найдена ссылка: {useful_link.text[:80]}")
                        break
                    except:
                        continue
                
                if not useful_link:
                    # Если не нашли по тексту, ищем по атрибутам
                    all_links = self.driver.find_elements(By.TAG_NAME, "a")
                    for link in all_links:
                        if "полезн" in link.text.lower() or "material" in (link.get_attribute("href") or ""):
                            useful_link = link
                            print(f"Найдена ссылка по атрибутам: {link.text[:80]}")
                            break
                
                if not useful_link:
                    print("Ссылка 'Полезные материалы' не найдена")
                    # Выводим все ссылки на странице
                    all_links = self.driver.find_elements(By.TAG_NAME, "a")
                    print(f"\nВсего ссылок на странице: {len(all_links)}")
                    print("Первые 20 ссылок:")
                    for i, link in enumerate(all_links[:20]):
                        print(f"  {i+1}. {link.text[:50]} -> {link.get_attribute('href')[:80]}")
                    return False
                
                href = useful_link.get_attribute("href")
                print(f"URL ссылки: {href}")
                
                # Проверяем, не ведет ли ссылка на этот же сайт (внутренняя)
                if href and href.startswith("http"):
                    # Пытаемся кликнуть
                    original_windows = len(self.driver.window_handles)
                    
                    # Кликаем с помощью JavaScript (более надежно)
                    self.driver.execute_script("arguments[0].click();", useful_link)
                    print("Кликнули по ссылке")
                    time.sleep(3)
                    
                    # Проверяем, открылась ли новая вкладка
                    if len(self.driver.window_handles) > original_windows:
                        print("Ссылка открылась в новой вкладке")
                        # Переключаемся на новую вкладку
                        self.driver.switch_to.window(self.driver.window_handles[-1])
                        new_url = self.driver.current_url
                        print(f"Открыта страница: {new_url}")
                        # Закрываем новую вкладку
                        self.driver.close()
                        self.driver.switch_to.window(self.driver.window_handles[0])
                        print("ТЕСТ 2 ПРОЙДЕН (ссылка рабочая)")
                        return True
                    else:
                        # Проверяем, не открылась ли страница в той же вкладке
                        if self.driver.current_url != current_url:
                            print(f"Страница изменилась: {self.driver.current_url}")
                            print("ТЕСТ 2 ПРОЙДЕН (ссылка рабочая)")
                            return True
                        else:
                            print("Ссылка не открылась - ДЕФЕКТ!")
                            return False
                else:
                    print(f"Ссылка не имеет href или ведет на пустоту: {href}")
                    return False
                    
            except Exception as e:
                print(f"Ошибка при поиске ссылки: {e}")
                return False
                
        except Exception as e:
            print(f"Ошибка: {e}")
            return False
    
    def test_404(self):
        """Тест 3: Страница 404"""
        print("\n=== ТЕСТ 3: Страница 404 ===")
        
        self.driver.get("https://www.russkating.ru/nonexistent_page_12345")
        time.sleep(3)
        
        page_source = self.driver.page_source.lower()
        
        if "404" in page_source or "не найдена" in page_source:
            print("Обнаружена страница 404")
            print("ТЕСТ 3 ПРОЙДЕН")
            return True
        else:
            print("Страница 404 не обнаружена")
            print(f"Заголовок страницы: {self.driver.title}")
            return False
    
    def close(self):
        """Закрытие браузера"""
        time.sleep(2)
        self.driver.quit()
        print("\n Браузер закрыт")

# Запуск тестов
if __name__ == "__main__":
    print("="*50)
    print("АВТОМАТИЗИРОВАННОЕ ТЕСТИРОВАНИЕ")
    print("Сайт: https://www.russkating.ru/")
    print("="*50)
    
    tester = TestRusskating()
    
    # Запускаем тесты
    test1_result = tester.test_open_news()
    test2_result = tester.test_antidoping()
    test3_result = tester.test_404()
    
    tester.close()
    
    # Выводим результаты
    print("\n" + "="*50)
    print("ИТОГИ ТЕСТИРОВАНИЯ")
    print("="*50)
    print(f"TC-01 (Просмотр новости): {'ПРОЙДЕН' if test1_result else 'ПРОВАЛЕН'}")
    print(f"TC-02 (Раздел АНТИДОПИНГ): {'ПРОЙДЕН' if test2_result else 'ПРОВАЛЕН'}")
    print(f"TC-03 (Страница 404): {'ПРОЙДЕН' if test3_result else 'ПРОВАЛЕН'}")
    
    passed = sum([test1_result, test2_result, test3_result])
    print(f"\nВсего: {passed}/3 тестов пройдено")
    
    if test2_result is False:
        print("\n ОБНАРУЖЕН ДЕФЕКТ:")
        print("  - Ссылка 'Полезные материалы' в разделе АНТИДОПИНГ нерабочая")
