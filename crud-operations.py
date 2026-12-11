import sqlite3
from sqlite3 import (
	Connection as SQLiteConnection,
	Cursor     as SQLiteCursor
)

class Database:
	def __init__(self, path: str):
		self.path: str = path;
		self.conn: SQLiteConnection = sqlite3.connect(path)
		self.cur : SQLiteCursor     = self.conn.cursor()

		self.cur.execute('''
			CREATE TABLE IF NOT EXISTS Students (
				id      INTEGER UNIQUE PRIMARY KEY,
				name    TEXT NOT NULL,
				address TEXT,
				age     INT NOT NULL
			)
		''')

	def add(self, name: str, address: str, age: int) -> bool:
		try:
			self.cur.execute(
				'INSERT INTO Students (name, address, age) VALUES (?, ?, ?)',
				(name, address, age)
			)
			self.conn.commit()
			return True
		except Exception as e:
			print('Error:', e)
			return False

	def update(self, id: int, field: str, value) -> bool:
		try:
			self.cur.execute(f'UPDATE Students SET {field}="{value}" WHERE id={id}')
			return True
		except Exception as e:
			print('Error:', e)
			return False

	def remove(self, id: int) -> bool:
		try:
			self.cur.execute(f'DELETE FROM Students WHERE id="{id}"')
			self.conn.commit()
			return True
		except Exception as e:
			print('Error:', e)
			return False

	def search(self, field: str, value) -> list[tuple[int, str, str, int]] | None:
		try:
			self.cur.execute(
				f'SELECT id, name, address, age FROM Students WHERE {field}="{value}"'
			)
			return self.cur.fetchall()
		except Exception as e:
			print('Error:', e)
			return None

	def print_records(self) -> None:
		self.cur.execute('SELECT * FROM Students ORDER BY id')
		records: list = self.cur.fetchall()
		if len(records) == 0:
			print("No records in database!\n")
			return

		MIN_WIDTH: int = 3
		widths: list[int] = [MIN_WIDTH] * len(records[0])
		for row in records:
			for idx in range(0, len(row)):
				widths[idx] = max(len(str(row[idx])), widths[idx])

		for	idx, title in enumerate(['ID', 'Name', 'Address', 'Age']):
			if idx != 0: print(' | ', end='')
			print(f'{title:^{widths[idx]}}', end='')

		print()
		for row in records:
			for idx, element in enumerate(row):
				if idx != 0: print(' | ', end='')
				print(f'{str(element):>{widths[idx]}}', end='')
			print()
		print()


def input_add_record(db: Database) -> None:
	print()
	name   : str = input("Enter the student's name: ")
	address: str = input("Enter the student's address: ")
	age    : int = int(input("Enter the student's age: "))
	if db.add(name, address, age):
		print("Record had been addedd", end='\n\n')


def input_update_record(db: Database) -> None:
	id   : int = int(input("Enter the student ID: "))
	field: str = input("Enter the name of field to update (name, address, age): ")
	value: str = input("Enter new value: ")
	if db.update(id, field, int(value) if field == 'age' else value):
		print("Record had been updated", end='\n\n')


def input_search_record(db: Database) -> None:
	field: str = input("Enter the name of field to search (name, address, age): ")
	value: str = input(f"Enter the student's {field}: ")
	results = db.search(field, int(value) if field == 'age' else value)
	if results is None or len(results) == 0:
		print(f'Student with {field} "{value}" does not exists', end='\n\n')
		return

	print(f"Found student{'' if len(results) == 1 else 's'}:")
	for result in results:
		print("  ID     :", result[0])
		print("  Name   :", result[1])
		print("  Address:", result[2])
		print("  Age    :", result[3])
		print()


def input_delete_record(db: Database) -> None:
	id: int = int(input("Enter the student ID: "))
	if db.remove(id):
		print(f"Student #{id} was successfully deleted", end='\n\n')


def main() -> int:
	db = Database('students.db')

	while True:
		print('Please, enter the number of action you want to perform:')
		print('1. Add record')
		print('2. Update record')
		print('3. Search record')
		print('4. Delete record')
		print('5. List records')
		print('0. Exit')
		print()

		action: str = input(">> ")
		match action[0]:
			case '0': return 0
			case '1': input_add_record(db)
			case '2': input_update_record(db)
			case '3': input_search_record(db)
			case '4': input_delete_record(db)
			case '5':
				print()
				db.print_records()

if __name__ == '__main__':
	exit(main())
