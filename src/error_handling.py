##
## EPITECH PROJECT, 2023
## 308reedpipes [WSL: Ubuntu-22.04]
## File description:
## error_handling
##


def display_usage():
    print(
        "USAGE\n"
        "\t./308reedpipes r0 r5 r10 r15 r20 n\n"
        "\nDESCRIPTION\n"
        "\tr0\tradius (in cm) of pipe at the 0cm abscissa\n"
        "\tr5\tradius (in cm) of pipe at the 5cm abscissa\n"
        "\tr10\tradius (in cm) of pipe at the 10cm abscissa\n"
        "\tr15\tradius (in cm) of pipe at the 15cm abscissa\n"
        "\tr20\tradius (in cm) of pipe at the 20cm abscissa\n"
        "\tn\tnumber of points needed to display the radius"
    )
    exit(0)


def get_nb_type(type, int_nb):
    try:
        type(int_nb)
        status = True
    except:
        status = False
    return status


def args_handling(argv):

    if len(argv) == 2 and (argv[1] == "-h" or argv[1] == "-help"):
        return display_usage()
    if len(argv) != 7:
        raise TypeError
    for i in range(1, len(argv)):
        if get_nb_type(float, argv[i]) == False or float(argv[i]) <= 0:
            raise TypeError
