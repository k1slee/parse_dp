import pandas as pd
from datetime import datetime

def create_report_from_data(employee_id, start_date, end_date):
    """
    Создает отчет из данных которые вы экспортируете через DB Browser
    """
    print("ИНСТРУКЦИЯ:")
    print("1. Откройте database.sqlite в DB Browser for SQLite")
    print("2. Перейдите на вкладку 'Execute SQL'")
    print("3. Выполните этот запрос:")
    
    query = f"""
    SELECT employeeId, CreatedAt 
    FROM AccessGateWayEvents 
    WHERE employeeId = {employee_id}
    AND date(CreatedAt) BETWEEN '{start_date}' AND '{end_date}'
    ORDER BY CreatedAt
    """
    
    print(f"\n{query}")
    print("\n4. Экспортируйте результат в CSV (File -> Export -> Table to CSV file)")
    print("5. Сохраните как 'exported_data.csv' в папке с этим скриптом")
    print("6. Нажмите Enter чтобы продолжить...")
    
    input()
    
    try:
        
        df = pd.read_csv('exported_data.csv')
        
        if df.empty:
            print(" Файл exported_data.csv пустой или не найден")
            return
        
        print(f"Загружено {len(df)} записей из CSV")
        
        df['CreatedAt'] = pd.to_datetime(df['CreatedAt'])
        df['Date'] = df['CreatedAt'].dt.date
        df['Time'] = df['CreatedAt'].dt.time
        
        attendance_data = []
        for date, group in df.groupby('Date'):   
            if len(group) > 0:
                first_entry = group.iloc[0]
                last_entry = group.iloc[-1]
                
                attendance_data.append({
                    'Дата': date,
                    'Приход': first_entry['Time'],
                    'Уход': last_entry['Time']
                })
        
        
        report = []
        report.append("=" * 60)
        report.append("ОТЧЕТ О ПРИХОДАХ И УХОДАХ")
        report.append("=" * 60)
        report.append(f"Сотрудник: {employee_id}")
        report.append(f"Период: {start_date} - {end_date}")
        report.append(f"Дата формирования: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        report.append("-" * 60)
        report.append(f"{'Дата':<12} {'Приход':<10} {'Уход':<10}")
        report.append("-" * 60)
        
        for entry in sorted(attendance_data, key=lambda x: x['Дата']):
            report.append(f"{str(entry['Дата']):<12} {str(entry['Приход']):<10} {str(entry['Уход']):<10}")
        
        report.append("-" * 60)
        report.append(f"Всего дней: {len(attendance_data)}")
        report.append("=" * 60)
        
        report_text = "\n".join(report)
        print("\n" + report_text)
        
        
        filename = f"отчет_{employee_id}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(report_text)
        print(f"\n Отчет сохранен: {filename}")
        
    except Exception as e:
        print(f" Ошибка: {e}")


if __name__ == "__main__":
    create_report_from_data(481, "2024-10-01", "2024-10-31")