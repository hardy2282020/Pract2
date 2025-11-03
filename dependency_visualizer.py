import configparser
import sys
import os

class DependencyVisualizer:
    def __init__(self):
        self.config = configparser.ConfigParser()
        self.params = {
            'package_name': '',
            'repository_url': '',
            'test_mode': False,
            'package_version': '',
            'output_file': '',
            'ascii_tree': False,
            'filter_substring': ''
        }
    
    def load_config(self, config_file):
        """Загрузка конфигурации из INI файла"""
        try:
            print(f"Пытаюсь загрузить конфигурационный файл: {config_file}")
            print(f"Текущая директория: {os.getcwd()}")
            print(f"Файл существует: {os.path.exists(config_file)}")
            
            if not os.path.exists(config_file):
                files = os.listdir('.')
                print(f"Файлы в текущей директории: {files}")
                raise FileNotFoundError(f"Конфигурационный файл {config_file} не найден")
            
            # Покажем содержимое файла для отладки
            print("Содержимое файла:")
            with open(config_file, 'r', encoding='utf-8') as f:
                content = f.read()
                print(repr(content))  # repr покажет специальные символы
            
            self.config.read(config_file, encoding='utf-8')
            
            # Проверим какие секции есть в файле
            sections = self.config.sections()
            print(f"Секции в конфигурационном файле: {sections}")
            
            if not sections:
                # Если секций нет, попробуем прочитать файл по-другому
                print("Попытка чтения файла с разными кодировками...")
                encodings = ['utf-8', 'cp1251', 'latin-1']
                for encoding in encodings:
                    try:
                        self.config.read(config_file, encoding=encoding)
                        if self.config.sections():
                            print(f"Успешно прочитано с кодировкой: {encoding}")
                            break
                    except:
                        continue
            
            if 'Settings' not in self.config:
                raise ValueError("Секция [Settings] не найдена в конфигурационном файле")
            
            # Чтение параметров
            self.params['package_name'] = self.config['Settings'].get('package_name', '')
            self.params['repository_url'] = self.config['Settings'].get('repository_url', '')
            self.params['test_mode'] = self.config['Settings'].getboolean('test_mode', False)
            self.params['package_version'] = self.config['Settings'].get('package_version', '')
            self.params['output_file'] = self.config['Settings'].get('output_file', 'dependency_graph.png')
            self.params['ascii_tree'] = self.config['Settings'].getboolean('ascii_tree', False)
            self.params['filter_substring'] = self.config['Settings'].get('filter_substring', '')
            
            # Валидация обязательных параметров
            if not self.params['package_name']:
                raise ValueError("Имя пакета не указано")
            if not self.params['repository_url']:
                raise ValueError("URL репозитория не указан")
                
            print("Конфигурационный файл успешно загружен!")
                
        except Exception as e:
            raise ValueError(f"Ошибка загрузки конфигурации: {e}")
    
    def display_parameters(self):
        """Вывод всех параметров в формате ключ-значение"""
        print("=== Параметры конфигурации ===")
        for key, value in self.params.items():
            print(f"{key}: {value}")
        print("==============================")

def simulate_dependencies():
    """Имитация сбора зависимостей для тестирования"""
    print("\n=== ЭТАП 2: Сбор данных (имитация) ===")
    
    # Имитируем зависимости для пакета express
    dependencies = {
        "accepts": "~1.3.8",
        "array-flatten": "1.1.1", 
        "body-parser": "1.20.0",
        "content-disposition": "0.5.4",
        "content-type": "~1.0.4",
        "cookie": "0.4.1",
        "cookie-signature": "1.0.6",
        "debug": "2.6.9",
        "depd": "2.0.0"
    }
    
    print(f"Прямые зависимости пакета express:")
    for dep_name, dep_version in dependencies.items():
        print(f"  {dep_name}: {dep_version}")
    
    print(f"Всего зависимостей: {len(dependencies)}")
    return dependencies

def main():
    """Основная функция"""
    if len(sys.argv) != 2:
        print("Использование: python dependency_fixed.py <config_file>")
        print("Пример: python dependency_fixed.py config.ini")
        sys.exit(1)
    
    config_file = sys.argv[1]
    visualizer = DependencyVisualizer()
    
    try:
        # Этап 1: Загрузка конфигурации
        print("=== ЭТАП 1: Конфигурация ===")
        visualizer.load_config(config_file)
        visualizer.display_parameters()
        
        # Этап 2: Имитация сбора данных
        dependencies = simulate_dependencies()
        
        print("\n✅ Оба этапа выполнены успешно!")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()