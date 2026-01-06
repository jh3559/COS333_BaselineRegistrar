import sqlite3
import argparse
import sys
import contextlib
import textwrap

def table_print(rows):
    """print table in expected format"""
    table_title = '%5s %4s %6s %4s %s' % ("ClsId", "Dept",
                        "CrsNum", "Area", "Title")
    dashes = "----- ---- ------ ---- -----"
    print(table_title)
    print(dashes)
    for classid_var, dept_var, coursenum_var, area_var, \
    title_var in rows:
        area_var = area_var or ""
        title_var = title_var or ""
        all_but_title = "%5s %4s %6s %4s " % (classid_var, dept_var,
        coursenum_var, area_var)
        remaining_width = 72 - len(all_but_title)
        wrap = textwrap.wrap(title_var, width=remaining_width) or [""]
        print(all_but_title + wrap[0])

        space = len(all_but_title) * " "
        for following_row in wrap[1:]:
            print(space + following_row)

DATABASE_URL = 'file:reg.sqlite?mode=ro'

def main():
    """query registrar database from given args"""
    parser = argparse.ArgumentParser\
    (description = "Registrar application: " +
    "show overviews of classes")
    parser.add_argument("-d", metavar = "dept",
    help ="show only those classes whose department contains dept")
    parser.add_argument("-n", metavar = "num",
    help ="show only those classes whose course number contains num")
    parser.add_argument("-a", metavar = "area",
    help ="show only those classes whose distrib area contains area")
    parser.add_argument("-t", metavar = "title",
    help ="show only those classes whose course title contains title")
    args = parser.parse_args()
    try:
        with sqlite3.connect(DATABASE_URL, isolation_level=None,
            uri=True) as connection:

            with contextlib.closing(connection.cursor()) as cursor:
                dept = (args.d or '').lower()
                area = (args.a or '').lower()
                num = (args.n or '').lower()
                title = (args.t or '').lower()

                sql_code = '''
                    SELECT classes.classid, crosslistings.dept,
                    crosslistings.coursenum,
                    courses.area, courses.title
                    FROM classes, courses, crosslistings
                    WHERE classes.courseid = courses.courseid
                    AND courses.courseid= crosslistings.courseid
    '''

                all_args = []
                if dept:
                    escape = dept.replace("\\", "\\\\")\
                    .replace("_", r"\_").replace("%", r"\%")
                    dept_string = f"%{escape}%"
                    sql_code += " AND \
                    LOWER(crosslistings.dept) LIKE ? ESCAPE '\\'"
                    all_args.append(dept_string)

                if num:
                    escape = num.replace("\\", "\\\\").\
                    replace("_", r"\_").replace("%", r"\%")
                    num_string = f"%{escape}%"
                    sql_code += " AND \
                    LOWER(crosslistings.coursenum) LIKE ? ESCAPE '\\'"
                    all_args.append(num_string)

                if area:
                    escape = area.replace("\\", "\\\\")\
                    .replace("_", r"\_").replace("%", r"\%")
                    area_string = f"%{escape}%"
                    sql_code += " AND \
                    LOWER(courses.area) LIKE ? ESCAPE '\\'"
                    all_args.append(area_string)

                if title:
                    escape = title\
                    .replace("\\", "\\\\")\
                    .replace("_", r"\_").replace("%", r"\%")
                    #title_string = f"%{escape}%"
                    sql_code += " AND \
                    LOWER(courses.title) LIKE ? ESCAPE '\\'"
                    all_args.append(f"%{escape}%")

                sql_code += ''' ORDER by crosslistings.dept ASC,
                crosslistings.coursenum ASC, classes.classid ASC'''
                cursor.execute(sql_code, all_args)
                table_print(cursor.fetchall())

    except Exception as ex:
        print(f"{sys.argv[0]}: {ex}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
