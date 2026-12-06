import re
import dbcopy
import pytrellis
import nets

# Based on prior fuzzing conjecture that CIB_EBR
# 0,1,2, and DUMMY have the same layout.

shared_tiles = ["CIB_EBR1", "CIB_EBR2", "CIB_EBR_DUMMY"]

dcc_spine_re = re.compile(r'CLK[IO]([0-7])[TB]_DCC')

def dummy_conn_filter(conn):
    m = dcc_spine_re.search(conn.sink) or dcc_spine_re.search(conn.source)
    return not (m and m.group(1) in "1256")

def main():
    pytrellis.load_database("../../../database")

    for dest in shared_tiles:
        dbcopy.dbcopy("MachXO2", "LCMXO2-1200HC", "CIB_EBR0", dest, copy_conns=(dest != "CIB_EBR_DUMMY"))
        if dest == "CIB_EBR_DUMMY":
            # CIB_EBR_DUMMY positions only have DCCs on spines 0/3/4/7
            dbcopy.copy_conns_with_predicate("MachXO2", "LCMXO2-1200HC", "CIB_EBR0", dest, dummy_conn_filter)


if __name__ == "__main__":
    main()
