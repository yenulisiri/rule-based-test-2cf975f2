import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from rule-based code

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
    
    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)
    
    def test_subtract_functionality(self):
        result = self.calculator.subtract(10, 4)
        self.assertEqual(result, 6)
        self.assertEqual(self.calculator.getResult(), 6)
    
    def test_multiply_functionality(self):
        result = self.calculator.multiply(2, 6)
        self.assertEqual(result, 12)
        self.assertEqual(self.calculator.getResult(), 12)
    
    def test_divide_functionality(self):
        result = self.calculator.divide(20, 5)
        self.assertEqual(result, 4)
        self.assertEqual(self.calculator.getResult(), 4)
    
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)
    
    def test_clear_functionality(self):
        self.calculator.add(5, 5)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    def test_getResult_initial_value(self):
        self.assertEqual(self.calculator.getResult(), 0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, 3)
        self.assertEqual(result, -15)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10, 2)
        self.assertEqual(result, -5)

    def test_add_zero(self):
        result = self.calculator.add(5, 0)
        self.assertEqual(result, 5)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5, 0)
        self.assertEqual(result, 5)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)

    def test_divide_by_one(self):
        result = self.calculator.divide(5, 1)
        self.assertEqual(result, 5)
    
    def test_float_add(self):
        result = self.calculator.add(2.5, 3.5)
        self.assertEqual(result, 6.0)

    def test_float_subtract(self):
        result = self.calculator.subtract(5.5, 2.0)
        self.assertEqual(result, 3.5)

    def test_float_multiply(self):
        result = self.calculator.multiply(2.5, 2.0)
        self.assertEqual(result, 5.0)

    def test_float_divide(self):
        result = self.calculator.divide(7.5, 2.5)
        self.assertEqual(result, 3.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()
        self.ui.calculator = MagicMock()

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_addition(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(side_effect=[5, 3])
        self.ui.start()
        self.ui.calculator.add.assert_called_with(5, 3)
        self.ui.calculator.clear.assert_called()

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('builtins.print')
    def test_start_subtraction(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(side_effect=[10, 4])
        self.ui.start()
        self.ui.calculator.subtract.assert_called_with(10, 4)

    @patch('builtins.input', side_effect=['3', '2', '6', '6'])
    @patch('builtins.print')
    def test_start_multiplication(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(side_effect=[2, 6])
        self.ui.start()
        self.ui.calculator.multiply.assert_called_with(2, 6)

    @patch('builtins.input', side_effect=['4', '20', '5', '6'])
    @patch('builtins.print')
    def test_start_division(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(side_effect=[20, 5])
        self.ui.start()
        self.ui.calculator.divide.assert_called_with(20, 5)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_start_division_by_zero(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(side_effect=[10, 0])
        self.ui.start()

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_start_clear(self, mock_print, mock_input):
        self.ui.start()
        self.ui.calculator.clear.assert_called()

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()

    @patch('builtins.input', side_effect=['1', 'abc', '3', '6'])
    @patch('builtins.print')
    def test_start_invalid_number_input(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(side_effect=[ValueError("Invalid number"), 3.0])
        self.ui.getNumberInput.side_effect = [5, 3] # overwrite side effect.
        self.ui.start()

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('builtins.print')
    def test_start_keyboard_interrupt(self, mock_print, mock_input):
        self.ui.start()

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_performCalculation_add(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(return_value=5)
        self.ui.calculator.add.return_value = 10
        self.ui.performCalculation('1')
        self.ui.calculator.add.assert_called_with(5, 5)
        mock_print.assert_called()

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('builtins.print')
    def test_performCalculation_subtract(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(return_value=5)
        self.ui.calculator.subtract.return_value = 2
        self.ui.performCalculation('2')
        self.ui.calculator.subtract.assert_called_with(5, 5)
        mock_print.assert_called()

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('builtins.print')
    def test_performCalculation_multiply(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(return_value=5)
        self.ui.calculator.multiply.return_value = 15
        self.ui.performCalculation('3')
        self.ui.calculator.multiply.assert_called_with(5, 5)
        mock_print.assert_called()

    @patch('builtins.input', side_effect=['4', '5', '3', '6'])
    @patch('builtins.print')
    def test_performCalculation_divide(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(return_value=5)
        self.ui.calculator.divide.return_value = 1.666
        self.ui.performCalculation('4')
        self.ui.calculator.divide.assert_called_with(5, 5)
        mock_print.assert_called()

    @patch('builtins.input', side_effect=['4', '5', '0', '6'])
    @patch('builtins.print')
    def test_performCalculation_divide_by_zero(self, mock_print, mock_input):
        self.ui.getNumberInput = MagicMock(side_effect=[5, 0])
        self.ui.calculator.divide.side_effect = ValueError("Cannot divide by zero")
        self.ui.performCalculation('4')
        mock_print.assert_called()
    
    def test_getNumberInput_valid(self):
        with patch('builtins.input', return_value='123'):
            result = self.ui.getNumberInput("prompt")
            self.assertEqual(result, 123.0)

    def test_getNumberInput_invalid_then_valid(self):
        with patch('builtins.input', side_effect=['abc', '456']):
            with patch('builtins.print') as mock_print:
                result = self.ui.getNumberInput("prompt")
                self.assertEqual(result, 456.0)
                mock_print.assert_called_with("Please enter a valid number!")

if __name__ == '__main__':
    unittest.main()