class Salary:

    @classmethod
    def calculate(cls, basic, hra, da, tax):
        total_sal = basic + hra + da
        total_tax = total_sal * tax / 100
        net_sal = total_sal - total_tax
        return net_sal  