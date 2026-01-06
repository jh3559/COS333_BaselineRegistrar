import argparse
import contextlib
import sqlite3
import sys
import textwrap

DATABASE_URL = 'file:reg.sqlite?mode=ro'

def main():
    parser = argparse.ArgumentParser(description=
        "Registrar application: show details about a class")
    parser.add_argument("classid", type=int,
        help="the id of the class whose details should be shown")
    classid = parser.parse_args().classid
    try:
        with sqlite3.connect(DATABASE_URL,
            isolation_level=None, uri=True) as connection:

            with contextlib.closing(connection.cursor()) as cursor:
                # load data from classes
                cursor.execute("SELECT * FROM classes WHERE classid = ?"
                               , [str(classid)])
                row = cursor.fetchone()
                if row is None: # corner case: classid not found
                    print("regdetails.py: no class with classid " +
                        str(classid) + " exists", file=sys.stderr)
                    sys.exit(1)
                courseid = row[1]
                print('-------------')
                print('Class Details')
                print('-------------')
                print('Class Id: ' + str(classid))
                print(('Days: ' + row[2]).strip())
                print(('Start time: ' + row[3]).strip())
                print(('End time: ' + row[4]).strip())
                print(('Building: ' + row[5]).strip())
                print(('Room: ' + str(row[6])).strip())

                # load data from crosslistings
                cursor.execute("SELECT * FROM crosslistings WHERE " \
                "courseid = ?", [str(courseid)])
                table = cursor.fetchall()
                dep_nums = []
                for row in table:
                    dep_nums.append(row[1] + ' ' + row[2])
                dep_nums.sort()

                # load data from courses
                cursor.execute("SELECT * FROM courses WHERE \
                               courseid = ?", [str(courseid)])
                row = cursor.fetchone()
                print('--------------')
                print('Course Details')
                print('--------------')
                print('Course Id: ' + str(courseid))
                for dep_num in dep_nums:
                    print('Dept and Number: ' + dep_num)
                print(('Area: ' + row[1]).strip())
                print(textwrap.fill("Title: " + row[2],
                                    width=72, subsequent_indent='   '))
                print(textwrap.fill("Description: " + row[3],
                                    width=72, subsequent_indent='   '))
                print(textwrap.fill('Prerequisites: ' + row[4],
                                    width=72, subsequent_indent='   '))

                # load data from profs via profid in coursesprofs
                cursor.execute("SELECT * FROM coursesprofs WHERE " \
                "courseid = ?", [str(courseid)])
                table = cursor.fetchall()
                profnames = []
                for row in table:
                    cursor.execute("SELECT * FROM profs WHERE profid" \
                                "= ?", [str(row[1])])
                    profnames.append(cursor.fetchone()[1])
                profnames.sort()
                for profname in profnames:
                    print("Professor: " + profname)
    except Exception as ex:
        print("regdetails.py: " + str(ex), file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
