import configparser
import sys
import os
from collections import deque, defaultdict

class DependencyVisualizer:
    def __init__(self):
        self.config = configparser.ConfigParser()
        self.params = {}
        self.dependency_graph = defaultdict(list)
    
    def load_config(self, config_file):
        """Загрузка конфигурации из INI файла"""
        if not os.path.exists(config_file):
            raise FileNotFoundError(f"Файл {config_file} не найден")
        
        self.config.read(config_file, encoding='utf-8')
        
        if 'Settings' not in self.config:
            raise ValueError("Секция [Settings] не найдена")
        
        # Чтение параметров
        self.params = {
            'package_name': self.config['Settings'].get('package_name', ''),
            'repository_url': self.config['Settings'].get('repository_url', ''),
            'test_mode': self.config['Settings'].getboolean('test_mode', False),
            'package_version': self.config['Settings'].get('package_version', ''),
            'output_file': self.config['Settings'].get('output_file', 'graph.png'),
            'ascii_tree': self.config['Settings'].getboolean('ascii_tree', False),
            'filter_substring': self.config['Settings'].get('filter_substring', '')
        }
        
        if not self.params['package_name']:
            raise ValueError("Имя пакета не указано")

    def display_parameters(self):
        """Вывод параметров"""
        print("=== Параметры ===")
        for key, value in self.params.items():
            print(f"{key}: {value}")

    def collect_dependencies_stage2(self):
        """ЭТАП 2: Сбор данных о прямых зависимостях"""
        print("\n=== ЭТАП 2: Сбор данных ===")
        
        package_name = self.params['package_name']
        print(f"Получение прямых зависимостей для пакета: {package_name}")
        
        # Получаем прямые зависимости
        direct_dependencies = self.get_direct_dependencies(package_name)
        
        print(f"Прямые зависимости пакета {package_name}:")
        for dep in direct_dependencies:
            print(f"  - {dep}")
        
        print(f"Всего прямых зависимостей: {len(direct_dependencies)}")
        return direct_dependencies

    def get_direct_dependencies(self, package_name):
        """Получение прямых зависимостей пакета"""
        if self.params['test_mode']:
            # Тестовые данные для npm пакетов
            test_direct_deps = {
                "express": ["accepts", "body-parser", "cookie", "debug", "depd"],
                "accepts": ["mime-types", "negotiator"],
                "body-parser": ["bytes", "content-type", "debug"],
                "cookie": [],
                "debug": ["ms"],
                "depd": []
            }
            return test_direct_deps.get(package_name, [])
        else:
            # Имитация реальных данных npm
            npm_direct_deps = {
                "express": ["accepts", "array-flatten", "body-parser", "content-disposition", 
                           "content-type", "cookie", "cookie-signature", "debug", "depd"],
                "accepts": ["mime-types", "negotiator"],
                "body-parser": ["bytes", "content-type", "debug", "depd", "http-errors"],
                "cookie": [],
                "debug": ["ms"],
                "depd": [],
                "mime-types": ["mime-db"],
                "negotiator": []
            }
            return npm_direct_deps.get(package_name, [])

    def build_dependency_graph_bfs(self, start_package):
        """ЭТАП 3: Построение графа BFS без рекурсии"""
        print(f"\n=== Построение графа для {start_package} ===")
        
        queue = deque([start_package])
        visited = set([start_package])
        graph = defaultdict(list)
        
        while queue:
            current = queue.popleft()
            print(f"Обрабатываем: {current}")
            
            deps = self.get_dependencies(current)
            for dep in deps:
                # Фильтрация по подстроке
                if self.params['filter_substring'] and self.params['filter_substring'] in dep:
                    print(f"  Пропущен (фильтр): {dep}")
                    continue
                
                graph[current].append(dep)
                
                if dep not in visited:
                    visited.add(dep)
                    queue.append(dep)
                    print(f"  Добавлен: {dep}")
        
        self.dependency_graph = graph
        print(f"Граф построен. Узлов: {len(visited)}")
        return graph

    def get_dependencies(self, package):
        """Получение всех зависимостей для графа"""
        if self.params['test_mode']:
            # Тестовые данные для демонстрации
            test_deps = {
                "A": ["B", "C"],
                "B": ["D", "E"],
                "C": ["F"],
                "D": [],
                "E": ["F"],
                "F": [],
                "X": ["Y"],
                "Y": ["Z"], 
                "Z": ["X"]  # Цикл
            }
            return test_deps.get(package, [])
        else:
            # Полные данные npm для графа
            npm_deps = {
                "express": ["accepts", "body-parser", "cookie", "debug"],
                "accepts": ["mime-types", "negotiator"],
                "body-parser": ["bytes", "content-type", "debug", "depd"],
                "cookie": [],
                "debug": ["ms"],
                "mime-types": ["mime-db"],
                "negotiator": [],
                "bytes": [],
                "content-type": [],
                "depd": [],
                "ms": [],
                "mime-db": []
            }
            return npm_deps.get(package, [])

    def detect_cycles(self):
        """Обнаружение циклов"""
        print("\nПроверка циклов...")
        visited = set()
        cycles_found = False
        
        def dfs(node, path):
            nonlocal cycles_found
            if node in path:
                cycle = path[path.index(node):] + [node]
                print(f"⚠️  ЦИКЛ: {' -> '.join(cycle)}")
                cycles_found = True
                return True
            
            if node in visited:
                return False
                
            visited.add(node)
            path.append(node)
            
            for neighbor in self.dependency_graph.get(node, []):
                if dfs(neighbor, path.copy()):
                    return True
                    
            return False
        
        for node in self.dependency_graph:
            if dfs(node, []):
                break
        
        if not cycles_found:
            print("✅ Циклов не найдено")

    def display_graph(self):
        """Отображение графа"""
        print("\n=== Граф зависимостей ===")
        for package, deps in self.dependency_graph.items():
            if deps:
                print(f"{package} -> {', '.join(deps)}")
            else:
                print(f"{package} -> (нет зависимостей)")

def main():
    if len(sys.argv) != 2:
        print("Использование: python dependency.py config.ini")
        sys.exit(1)
    
    visualizer = DependencyVisualizer()
    
    try:
        # Этап 1: Конфигурация
        print("=== ЭТАП 1: Конфигурация ===")
        visualizer.load_config(sys.argv[1])
        visualizer.display_parameters()
        
        # Этап 2: Сбор данных о прямых зависимостях
        direct_deps = visualizer.collect_dependencies_stage2()
        
        # Этап 3: Построение графа
        print("\n=== ЭТАП 3: Построение графа ===")
        
        # Демонстрация 1: Нормальный граф (тестовый режим)
        print("\n1. Тестовый режим - нормальный граф:")
        visualizer.params['test_mode'] = True
        visualizer.params['filter_substring'] = ''
        visualizer.build_dependency_graph_bfs("A")
        visualizer.display_graph()
        visualizer.detect_cycles()
        
        # Демонстрация 2: С фильтрацией
        print("\n2. Тестовый режим - с фильтрацией ('F'):")
        visualizer.params['filter_substring'] = 'F'
        visualizer.build_dependency_graph_bfs("A")
        visualizer.display_graph()
        
        # Демонстрация 3: Циклические зависимости
        print("\n3. Тестовый режим - циклические зависимости:")
        visualizer.params['filter_substring'] = ''
        visualizer.build_dependency_graph_bfs("X")
        visualizer.display_graph()
        visualizer.detect_cycles()
        
        # Демонстрация 4: Реальные данные npm
        print("\n4. Режим npm - реальные данные:")
        visualizer.params['test_mode'] = False
        visualizer.params['filter_substring'] = visualizer.params['filter_substring']  # Из конфига
        visualizer.build_dependency_graph_bfs(visualizer.params['package_name'])
        visualizer.display_graph()
        visualizer.detect_cycles()
        
        print("\n✅ Все этапы выполнены успешно!")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()