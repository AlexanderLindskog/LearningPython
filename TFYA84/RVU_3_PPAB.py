import math
import matplotlib.pyplot as plt


DATA = {
    "Al2O3": (1.7680, 0.00557),
    "Borsilikat": (1.4740, 0.00379),
    "Pyrex": (1.4740, 0.00379),
    "Borsilikatglas": (1.5035, 0.00434),
    "Flintglas1": (1.5542, 0.00710),
    "Flintglas2": (1.5961, 0.00880),
    "Flintglas3": (1.6221, 0.00970),
    "Flintglas4": (1.8332, 0.01972),
    "Kronglas1": (1.5646, 0.00649),
    "Kronglas2": (1.5593, 0.00572),
    "Kronglas3": (1.5969, 0.00572),
    "Kronglas4": (1.5043, 0.00455),
    "Kvartsglas": (1.4580, 0.00354),
}


class PPAB:

    def __init__(self, lambda_r, gamma_r, lambda_b, gamma_b, beta):
        self.lambda_r, self.lambda_b = lambda_r, lambda_b
        self.gamma_r, self.gamma_b = math.radians(gamma_r), math.radians(gamma_b)
        self.beta = math.radians(beta)

        self.n_r, self.n_b = self.calc_n()
        self.material_r, self.material_b = self.find_best_material()
        self.n_g_r = DATA[self.material_r][0] + DATA[self.material_r][1] / 0.550 ** 2
        self.D_n_r = -2 * DATA[self.material_r][1] / 0.550 ** 3
        self.n_g_b = DATA[self.material_b][0] + DATA[self.material_b][1] / 0.550 ** 2
        self.D_n_b = -2 * DATA[self.material_b][1] / 0.550 ** 3

        self.A_optimal, self.B_optimal = self.calc_AB()
        self.n_g_optimal = self.A_optimal + self.B_optimal / 0.550 ** 2
        self.D_n_optimal = -2 * self.B_optimal / 0.550 ** 3

    def __str__(self):
        return_str = "\n"
        if self.material_r == self.material_b:
            return_str += (f"Material = {self.material_r}:\n" 
                           f"\tA: {DATA[self.material_r][0]}\n\tB: {DATA[self.material_r][1]}\n"
                           f"\tn_g = {self.n_g_r}\n\tD_n = {self.D_n_r}\n")
        else:
            return_str += (f"Lambda = {self.lambda_r}:\n"
                           f"\tMaterial: {self.material_r}\n\tn_g = {self.n_g_r}\n\tD_n = {self.D_n_r}\n"
                           f"\tA: {DATA[self.material_r][0]}\n\tB: {DATA[self.material_r][1]}\n"
                           f"Lambda = {self.lambda_b}:\n"
                           f"\tMaterial: {self.material_b}\n\tn_g = {self.n_g_b}\n\tD_n = {self.D_n_b}\n"
                           f"\tA: {DATA[self.material_b][0]}\n\tB: {DATA[self.material_b][1]}\n")

        return_str += (f"Optimal:\n\tA: {self.A_optimal}\n\tB: {self.B_optimal}\n"
                       f"\tn_g = {self.n_g_optimal}\n\tD_n = {self.D_n_optimal}")
        return return_str

    def calc_n(self):
        n_r = math.cos(self.beta - self.gamma_r) / math.cos(self.beta)
        n_b = math.cos(self.beta - self.gamma_b) / math.cos(self.beta)
        return n_r, n_b

    def calc_AB(self):
        lambda_r = self.lambda_r * 10 ** -3
        lambda_b = self.lambda_b * 10 ** -3

        A = self.n_r - (self.n_b - self.n_r) / (lambda_r ** 2 / lambda_b ** 2 - 1)
        B = (self.n_b - self.n_r) / (lambda_b ** -2 - lambda_r ** -2)
        return A, B

    def find_best_material(self):
        lambdas = ((self.lambda_r * 10 ** -3, self.n_r),
                   (self.lambda_b * 10 ** -3, self.n_b))

        materials = [None, None]
        for i, (lambda_, n) in enumerate(lambdas):
            n_diff = 420

            for glass, (A, B) in DATA.items():
                if abs(n - (A + B / lambda_ ** 2)) < n_diff:
                    n_diff = abs(n - (A + B / lambda_ ** 2))
                    materials[i] = glass
        return materials

    def material_plot(self, all_=False):
        if all_:
            for glass in DATA:
                plt.plot(range(400, 801, 20),
                         [DATA[glass][0] + DATA[glass][1] / (i * 10 ** -3) ** 2 for i in range(400, 801, 20)],
                         label=glass)
        else:
            plt.plot(range(400, 801, 20),
                     [DATA[self.material_r][0] + DATA[self.material_r][1] / (i * 10 ** -3) ** 2
                      for i in range(400, 801, 20)],
                     label=self.material_r)
        plt.plot(range(400, 801, 20),
                 [self.A_optimal + self.B_optimal / (i * 10 ** -3) ** 2 for i in range(400, 801, 20)],
                 label="optimal", linestyle='dashed')
        plt.legend()
        plt.xlabel("våglängd (nm)")
        plt.ylabel("Brytningsindex")
        plt.show()


if __name__ == '__main__':
    test = [  # lambda_r, gamma_r, lambda_b, gamma_b, beta
        PPAB(632, 26.517, 455, 27.286, 57),
        PPAB(645.0, 40.929, 452.0, 45.091, 48),
        PPAB(699.0, 22.493, 451, 23.634, 61)
    ]
    print(test[-1])
    test[-1].material_plot(all_=True)
