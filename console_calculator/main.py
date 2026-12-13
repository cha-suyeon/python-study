from calculator import Calculator


if __name__ == "__main__":
	calc = Calculator()
	result = 0
	print("==== CALCULATOR ====")

	while True:
		try:
			menu = int(input("메뉴 선택: "))
	
		except ValueError:
			print("오류: 숫자만 입력해주세요")
			continue

		if menu == 0:
			print("프로그램을 종료합니다.")
			calc.show_history()
			break

		elif not 1 <= menu <=4:
			print("잘못된 메뉴입니다.")
			continue
	

		try:
			number1 = float(input("첫 번째 숫자: "))
			number2 = float(input("두 번째 숫자: "))	

			if menu == 1:
				result = calc.add(number1, number2)
			elif menu == 2:
				result = calc.sub(number1, number2)
			elif menu == 3:
				result = calc.mul(number1, number2)
			elif menu == 4:
				result = calc.div(number1, number2)

		except ZeroDivisionError as e:
			print("오류: 0으로 나눌 수 없습니다.")	
		except ValueError:
			print("오류: 숫자만 입력해주세요.")
		except Exception as e:
			print(f"오류: 알 수 없는 오류가 발생했습니다: {e}")

        else:
		    print(f"결과: {result} ")
