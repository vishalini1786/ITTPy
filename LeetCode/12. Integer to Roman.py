class Solution:
    def intToRoman(self, num: int) -> str:
        # Define the value-to-symbol mapping ordered from largest to smallest
        roman_mapping = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
        ]
        
        result = []
        
        # Iterate through the mapping table
        for value, symbol in roman_mapping:
            # While the remaining number is greater than or equal to the current token value
            while num >= value:
                result.append(symbol)
                num -= value
                
        return "".join(result)
