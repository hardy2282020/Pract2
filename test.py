import sys

print("=== ЭТАП 1: Конфигурация ===")

# Параметры конфигурации (вместо файла)
params = {
    'package_name': 'express',
    'repository_url': 'https://registry.npmjs.org',
    'test_mode': False,
    'package_version': '4.18.2',
    'output_file': 'npm_dependencies.png',
    'ascii_tree': True,
    'filter_substring': 'test'
}

print("=== Параметры конфигурации ===")
for key, value in params.items():
    print(f"{key}: {value}")
print("==============================")

print("\n=== ЭТАП 2: Сбор данных (имитация) ===")

dependencies = {
    "accepts": "~1.3.8",
    "array-flatten": "1.1.1", 
    "body-parser": "1.20.0",
    "content-disposition": "0.5.4",
    "content-type": "~1.0.4",
    "cookie": "0.4.1"
}

print(f"Прямые зависимости пакета {params['package_name']}:")
for dep_name, dep_version in dependencies.items():
    print(f"  {dep_name}: {dep_version}")

print(f"Всего зависимостей: {len(dependencies)}")
print("\n✅ Оба этапа выполнены успешно!")