import math

Fraunhofer = (759.4,
              656.3,
              589.6,
              486.1,
              396.8)

GLASS = {
    'crown': {759.4: 1.5049,
              656.3: 1.5076,
              589.6: 1.5100,
              486.1: 1.5157,
              396.8: 1.5246},

    'flint': {759.4: 1.7032,
              656.3: 1.7103,
              589.6: 1.7171,
              486.1: 1.7346,
              396.8: 1.7659},

    'titanate': {759.4: 1.7870,
                 656.3: 1.7961,
                 589.6: 1.8052,
                 486.1: 1.8278,
                 396.8: 1.8704},

    'diamond': {759.4: 2.4063,
                656.3: 2.4088,
                589.6: 2.4173,
                486.1: 2.4305,
                396.8: 2.4614}
}

FILM = {
    'magnesiumflorid': {759.4: 1.3754,
                        656.3: 1.3766,
                        589.6: 1.3777,
                        486.1: 1.3802,
                        396.8: 1.3841},

    'litiumflorid': {759.4: 1.3894,
                     656.3: 1.3909,
                     589.6: 1.3921,
                     486.1: 1.3949,
                     396.8: 1.3991},

    'kalciumflorid': {759.4: 1.4310,
                      656.3: 1.4325,
                      589.6: 1.4338,
                      486.1: 1.4370,
                      396.8: 1.4421},

    'kiseldioxid': {759.4: 1.4613,
                    656.3: 1.4631,
                    589.6: 1.4648,
                    486.1: 1.4690,
                    396.8: 1.4759},

    'kaliumklorid': {759.4: 1.4839,
                     656.3: 1.4871,
                     589.6: 1.4903,
                     486.1: 1.4982,
                     396.8: 1.5114}
}

n_luft = 1.00028


class ARCoat:

    def __init__(self, lambda_min, T_min, lens_material, lenses):
        self.lambda_min = lambda_min
        self.T_min = T_min
        self.lens_material = lens_material
        self.lenses = lenses

        self.optimal_fraunhofer = min(Fraunhofer,
                                      key=lambda x: abs(x - self.lambda_min))
        self.optimal_n = self.find_optimal_n(self.lens_material)
        self.d_optimal = self.get_optimal_d()
        self.film_material = self.find_best_film_mat()
        self.film_n = FILM[self.film_material][self.optimal_fraunhofer]
        self.film_d = self.optimal_fraunhofer / (4 * self.film_n)
        self.film_R = self.get_R()
        self.film_T = 1 - self.film_R
        self.N = self.find_N()

    def __str__(self):
        ans = f"""Givet: 
N = {self.lenses}, Tmin: {self.T_min}, lambda_min: {self.lambda_min}, glas: {self.lens_material}

Beräknat:
optimal film: n={self.optimal_n:.3f}, tjocklek: {self.d_optimal:.1f} nm
bäst filmmaterial: {self.film_material}, n: {self.film_n:.3f}, d: {self.film_d:.1f} nm
En belagd yta: R={self.film_R * 100:.2f} %, T={self.film_T * 100:.2f} %
Slutgiltig transmittans: {self.get_T_tot(self.N) * 100:.2f} %
antal beläggningar: {self.N}
"""
        return ans

    def find_optimal_n(self, lens_material):
        return math.sqrt(n_luft * GLASS[lens_material][self.optimal_fraunhofer])

    def get_optimal_d(self):
        return self.optimal_fraunhofer / (4 * self.optimal_n)  # self.lambda_min / (4 * self.optimal_n)

    def find_best_film_mat(self):
        return min(FILM, key=lambda x: abs(self.optimal_n - FILM[x][self.optimal_fraunhofer]))

    def get_R(self):
        R_air_film = ((self.film_n - n_luft)
                      / (self.film_n + n_luft)) ** 2
        R_film_lens = ((self.film_n - GLASS[self.lens_material][self.optimal_fraunhofer])
                       / (self.film_n + GLASS[self.lens_material][self.optimal_fraunhofer])) ** 2
        step_eq = R_air_film + R_film_lens - 2 * math.sqrt(R_film_lens * R_air_film)
        return step_eq / (1 + step_eq)

    def find_N(self):
        n = 0

        while self.get_T_tot(n) < self.T_min and n < self.lenses:
            n += 1

        return n

    def get_T_tot(self, films):
        R = ((GLASS[self.lens_material][self.optimal_fraunhofer] - n_luft)
             / (GLASS[self.lens_material][self.optimal_fraunhofer] + n_luft)) ** 2
        return (1 - self.film_R) ** films * (1 - R) ** (self.lenses - films)


def main():
    lins = ARCoat(550, 0.7, 'crown', 16)
    print(lins)
    lins2 = ARCoat(500, 0.7, 'crown', 16)
    print(lins2)
    lins3 = ARCoat(486.1, 0.7, 'crown', 16)
    print(lins3)
    lins4 = ARCoat(645, .78, 'diamond', 22)
    print(lins4)
    lins5 = ARCoat(396.8, 1, 'diamond', 18)
    print(lins5)


if __name__ == '__main__':
    main()
