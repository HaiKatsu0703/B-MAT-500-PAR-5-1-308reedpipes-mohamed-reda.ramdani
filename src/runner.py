##
## EPITECH PROJECT, 2022
## 307multigrains [WSL: Ubuntu-22.04]
## File description:
## runner
##


class Runner:
    def __init__(self, argv):
        self.args = argv
        self.len_args = len(self.args)

    def put_args_in_list(self):
        for i in range(1, self.len_args):
            self.list_args.append(self.args[i])
        # print("self.list_args =", self.list_args)
   
    def runner(self):
        print("OK")
