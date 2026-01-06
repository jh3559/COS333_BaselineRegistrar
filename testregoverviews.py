#!/usr/bin/env python

#-----------------------------------------------------------------------
# testregoverviews.py
# Author: Bob Dondero
#-----------------------------------------------------------------------

import os
import sys

#-----------------------------------------------------------------------

MAX_LINE_LENGTH = 72
UNDERLINE = '-' * MAX_LINE_LENGTH

#-----------------------------------------------------------------------

def print_flush(message):
    print(message)
    sys.stdout.flush()

#-----------------------------------------------------------------------

def exec_command(program, args):

    print_flush(UNDERLINE)
    command = 'python ' + program + ' ' + args
    print_flush(command)
    exit_status = os.system(command)
    if os.name == 'nt':  # Running on MS Windows?
        print_flush('Exit status = ' + str(exit_status))
    else:
        print_flush('Exit status = ' + str(os.WEXITSTATUS(exit_status)))

#-----------------------------------------------------------------------

def main():

    if len(sys.argv) != 2:
        print('usage: ' + sys.argv[0] + ' regprogram', file=sys.stderr)
        sys.exit(1)

    program = sys.argv[1]

    exec_command(program, '-d COS')
    exec_command(program, '-d COS -a qr -n 2 -t intro')
    # Add more tests here.
    exec_command(program, '-d COS')
    exec_command(program, '-n 333')
    exec_command(program, '-n b')
    exec_command(program, '-a Qr')
    exec_command(program, '-t intro')
    exec_command(program, '-t science')

    #wildcards
    exec_command(program, '-t C_S')
    exec_command(program, '-t c%S')
    exec_command(program, '-t c_S')
    exec_command(program, '-n 3_3')
    exec_command(program, '-n 3%3')
    exec_command(program, '-a q_r')
    exec_command(program, '-a q%r')
    exec_command(program, '-t c%s')
    exec_command(program, '-t c_s')



    exec_command(program, '-d cos -n 3')
    exec_command(program, '-t "Intro)!;')
    exec_command(program, '-d cos -a qr -n 2 -t intro')
    #trailing whitespace
    exec_command(program, '-t "Independent Study"')
    exec_command(program, '-t "Independent Study "')
    exec_command(program, '-t "Independent Study  "')
    exec_command(program, '-t " Independent Study"')
    exec_command(program, '-t "  Independent Study"')
    exec_command(program, '-d "COS"')
    exec_command(program, '-d "COS "')
    exec_command(program, '-d "COS  "')
    exec_command(program, '-d " COS"')
    exec_command(program, '-d "  COS"')
    exec_command(program, '-a "qr"')
    exec_command(program, '-a "qr "')
    exec_command(program, '-a "qr  "')
    exec_command(program, '-a " qr"')
    exec_command(program, '-a "  qr"')

    exec_command(program, '-n "333"')
    exec_command(program, '-n "333 "')
    exec_command(program, '-n "333  "')
    exec_command(program, '-n " 333"')
    exec_command(program, '-n "  333"')

    exec_command(program, '-t chloé')
    exec_command(program, '-n "33\"3"')
    exec_command(program, '-d COS -d ECE')

    exec_command(program, '-d COS -a ja -n 00000 -t "Non-existent"')


    exec_command(program, '-t=-c')

    #errors
    exec_command(program, 'd cos')
    exec_command(program, '-b')
    exec_command(program, '-a qr -t')
    exec_command(program, '-a -d cos')
    exec_command(program, '-a -')
    exec_command(program, '')

    #errors with args

    exec_command(program, 'a qr')
    exec_command(program, '-A qr')
    exec_command(program, '"-a " qr')
    exec_command(program, '-a qr st')
    exec_command(program, '-a')
    exec_command(program, '-a qr -d')
    exec_command(program, '-a -d cos')
    exec_command(program, '-x')
    exec_command(program, '-h')
    exec_command(program, '-h cos')



#-----------------------------------------------------------------------

if __name__ == '__main__':
    main()
