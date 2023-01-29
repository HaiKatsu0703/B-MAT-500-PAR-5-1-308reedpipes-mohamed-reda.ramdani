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
        self.vec_res = [] # list to complete for the print vector result
        self.abs_list = [] # list to complete for the print of abs value
        self.rad_list = [] # list to complete for the print of rad value


    def put_args_in_list(self):
        list_args = []
        for i in range(1, self.len_args):
            list_args.append(float(self.args[i]))
        #print("list_args =", list_args)
        return list_args

    def linear_sys(self):
        linear = []
        for i in range(3):
            linear.append(6 *((self.list_args[i+2] - self.list_args[i+1] * 2 + self.list_args[i])) / 50)
        return linear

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
        self.vec_res = [0.0, 0.0, 0.0, 0.2, 0.0] # to remove
        vec = self.get_vector()
        vec_display = []
        print(vec)
        for i in range (len(vec)):
            if round(vec[i], 1) == -0.0:
                vec_display.append(0.0)
            else:
                vec_display.append(round(vec[i], 1))
        print("vector result: [%.1f, %.1f, %.1f, %.1f, %.1f]" % (vec_display[0], vec_display[1], vec_display[2], vec_display[3], vec_display[4]))
        


    def display_vector_result(self):
        print("vector result: [", end='')
        for i in range(len(self.vec_res)):
            if i == len(self.vec_res) - 1:
                print(f"{self.vec_res[-1]:.1f}]")
                break
            print(f"{self.vec_res[i]:.1f}, ", end="")       
        
    def fill_abs_list(self): # abs_list to fill here
        first_point_abs = 0.0
        last_point_abs = 20.0
        self.abs_list = [first_point_abs, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, last_point_abs] # to remove


    def fill_rad_list(self): # rad_list to fill here
        first_point_rad = self.list_args[0]
        last_point_rad = self.list_args[-2]
        self.rad_list = [first_point_rad, 1.7, 1.9, 2.1, 2.1, 2.0, 1.8, 1.8, 2.4, 3.5, last_point_rad] # to remove


    def display_all(self):
        for i in range(int(self.list_args[-1])):
            print("abscissa:", f"{self.abs_list[i]:.1f}", "cm\tradius:", f"{self.rad_list[i]:.1f}", "cm")


    def runner(self):
        self.fill_vec_res_list()
        #self.display_vector_result()
        #self.fill_abs_list()
        #self.fill_rad_list()
        #self.display_all()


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