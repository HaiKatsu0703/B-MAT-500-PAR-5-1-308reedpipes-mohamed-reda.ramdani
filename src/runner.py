##
## EPITECH PROJECT, 2023
## 308reedpipes [WSL: Ubuntu-22.04]
## File description:
## runner
##


class Runner:
    def __init__(self, argv):
        self.args = argv
        self.len_args = len(self.args)
        self.list_args = self.put_args_in_list()
        self.vec_res = []
        self.pipe_radii = [0, 5, 10, 15, 20]
        self.linear = []


    def put_args_in_list(self):
        list_args = []
        for i in range(1, self.len_args):
            list_args.append(float(self.args[i]))
        return list_args


    def linear_sys(self):
        for i in range(3):
            self.linear.append(6 *((self.list_args[i+2] - self.list_args[i+1] * 2 + self.list_args[i])) / 50)
        return self.linear


    def calc_vector(self, linear):
        final_vec = []
        middle_point = (linear[1] - (linear[0] + linear[2]) / 4) * 4 / 7
        for i in range(5):
            if i > 0 and i < 4:
                if i == 1:
                    final_vec.append(linear[0] / 2 - 0.25 * middle_point)
                elif i == 3:
                    final_vec.append(linear[2] / 2 - 0.25 * middle_point)
                elif i == 2:
                    final_vec.append(middle_point)
            else:
                final_vec.append(0)
        return final_vec


    def get_vector(self):
        linear = self.linear_sys()
        return self.calc_vector(linear)


    def fill_vec_res_list(self):
        vec = self.get_vector()
        for i in range (len(vec)):
            self.vec_res.append(vec[i])
        

    def display_vector_result(self):
        print("vector result: [", end='')
        for i in range(len(self.vec_res)):
            if i == len(self.vec_res) - 1:
                if round(self.vec_res[i], 1) == -0.0:
                    print("0.0]")
                    break
                else:
                    print(str(round(self.vec_res[i], 1)) + "]")
            else:
                if round(self.vec_res[i], 1) == -0.0:
                    print("0.0, ", end="")       
                else:
                    print(str(round(self.vec_res[i], 1)) + ", ", end="")


    def get_radius_list(self):
        rad_list = []
        for i in range(len(self.list_args) - 1):
            rad_list.append(self.list_args[i])
        return rad_list

    def get_abs_value(self, nb_point, i):
        abs_value = round(20 / (nb_point - 1) * i, 1)
        return abs_value


    def get_radius_value(self, nb_point_it, nb_point, pipe_radii, rad_lst, vec_res):
        current_nb_point = int(nb_point_it)
        pa1 = -vec_res[current_nb_point - 1] / 30
        pa2 = (nb_point-pipe_radii[current_nb_point])**3
        a = pa1 * pa2
        pb1 = vec_res[current_nb_point] / 30 
        pb2 = (nb_point - pipe_radii[current_nb_point - 1])**3
        b = pb1 * pb2
        pc1 = (rad_lst[current_nb_point - 1] / 5) - (5 / 6) * vec_res[current_nb_point - 1]
        pc2 = nb_point-pipe_radii[current_nb_point]
        c = pc1 *pc2
        pd1 = rad_lst[current_nb_point] / 5 - (5 / 6) * vec_res[current_nb_point]
        pd2 = nb_point-pipe_radii[current_nb_point - 1]
        d = pd1 * pd2
        res = (a + b - c + d)
        return res


    def display_all(self):
        nb_point = int(self.list_args[-1])
        for i in range(nb_point - 1):
            if i >= nb_point:
                break
            else:
                rad_value = self.get_radius_value((self.get_abs_value(nb_point, i)/5) + 1, self.get_abs_value(nb_point, i), self.pipe_radii, self.get_radius_list(), self.vec_res)
                print("abscissa:", f"{self.get_abs_value(nb_point, i):.1f}", "cm\tradius:", f"{round(rad_value, 2):.1f}", "cm")
        last_rad_value = self.get_radius_value(4, 20, self.pipe_radii, self.get_radius_list(), self.vec_res)
        print("abscissa: 20.0 cm\tradius:", f"{round(last_rad_value, 2):.1f}", "cm")


    def runner(self):
        self.fill_vec_res_list()
        self.display_vector_result()
        self.display_all()


# Memo: Subject example
#
#./308reedpipes 1.5 2 2 2 5 11
# vector result: [0.0, 0.0, 0.0, 0.2, 0.0]
# abscissa: 0.0 cm radius:  1.5 cm
# abscissa: 2.0 cm radius:  1.7 cm
# abscissa: 4.0 cm radius:  1.9 cm
# abscissa: 6.0 cm radius:  2.1 cm
# abscissa: 8.0 cm radius:  2.1 cm
# abscissa: 10.0 cm radius: 2.0 cm
# abscissa: 12.0 cm radius: 1.8 cm
# abscissa: 14.0 cm radius: 1.8 cm
# abscissa: 16.0 cm radius: 2.4 cm
# abscissa: 18.0 cm radius: 3.5 cm
# abscissa: 20.0 cm radius: 5.0 cm
#
#
# ./308reedpipes 2 3 2 4 5 13
# vector result: [0.0, -0.2, 0.3, -0.1, 0.0]
# abscissa: 0.0 cm radius: 2.0 cm
# abscissa: 1.7 cm radius: 2.6 cm
# abscissa: 3.3 cm radius: 3.0 cm
# abscissa: 5.0 cm radius: 3.0 cm
# abscissa: 6.7 cm radius: 2.6 cm
# abscissa: 8.3 cm radius: 2.2 cm
# abscissa: 10.0 cm radius: 2.0 cm
# abscissa: 11.7 cm radius: 2.4 cm
# abscissa: 13.3 cm radius: 3.2 cm
# abscissa: 15.0 cm radius: 4.0 cm
# abscissa: 16.7 cm radius: 4.5 cm
# abscissa: 18.3 cm radius: 4.8 cm
# abscissa: 20.0 cm radius: 5.0 cm