import re
import dbcopy
import pytrellis
import nets

# Based on prior fuzzing conjecture that CIB_EBR
# 0,1,2, and DUMMY have the same layout.

shared_tiles = ["CIB_EBR1", "CIB_EBR2", "CIB_EBR_DUMMY"]
shared_tiles_10k = ["CIB_EBR1_10K", "CIB_EBR2_10K", "CIB_EBR_DUMMY_10K"]

dcc_spine_re = re.compile(r'CLK[IO]([0-7])[TB]_DCC')

def dummy_conn_filter(conn):
    m = dcc_spine_re.search(conn.sink) or dcc_spine_re.search(conn.source)
    return not (m and m.group(1) in "1256")

def main():
    pytrellis.load_database("../../../database")

    for dest in shared_tiles:
        dbcopy.dbcopy("MachXO3", "LCMXO3-1300E", "CIB_EBR0", dest, copy_conns=(dest != "CIB_EBR_DUMMY"))
        if dest == "CIB_EBR_DUMMY":
            # CIB_EBR_DUMMY positions only have DCCs on spines 0/3/4/7
            dbcopy.copy_conns_with_predicate("MachXO3", "LCMXO3-1300E", "CIB_EBR0", dest, dummy_conn_filter)

    for dest in shared_tiles_10k:
        dbcopy.dbcopy("MachXO3", "LCMXO3-9400C", "CIB_EBR0_10K", dest)

if __name__ == "__main__":
    main()
