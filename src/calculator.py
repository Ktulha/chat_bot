class Calc:
    def add(self, a, b, err_msg):
        if type(a) == str or type(b) == str:
            return err_msg["type_error_msg"]

        return a + b

    def sub(self, a, b, err_msg):
        if type(a) == str or type(b) == str:
            return err_msg["type_error_msg"]
        return a - b

    def mul(self, a, b, err_msg):
        if type(a) == str or type(b) == str:
            return err_msg["type_error_msg"]
        return a * b

    def div(self, a, b, err_msg):
        if type(a) == str or type(b) == str:
            return err_msg["type_error_msg"]
        if b == 0:
            return err_msg["division_by_zero"]
        return a / b

    def power(self, a, b, err_msg):
        if type(a) == str or type(b) == str:
            return err_msg["type_error_msg"]
        return a ** b

    def sqrt(self, b, a, err_msg):
        if type(b) == str:
            return err_msg["type_error_msg"]
        if a < 0:
            return err_msg["neg_error_msg"]
        return a ** 0.5
