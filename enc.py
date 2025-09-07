
decoded = """
  0           0 RESUME                   0

  3           2 LOAD_CONST               0 (0)
              4 LOAD_CONST               1 (None)
              6 IMPORT_NAME              0 (os)
              8 STORE_NAME               0 (os)
             10 LOAD_CONST               0 (0)
             12 LOAD_CONST               1 (None)
             14 IMPORT_NAME              1 (sys)
             16 STORE_NAME               1 (sys)
             18 LOAD_CONST               0 (0)
             20 LOAD_CONST               1 (None)
             22 IMPORT_NAME              2 (re)
             24 STORE_NAME               2 (re)
             26 LOAD_CONST               0 (0)
             28 LOAD_CONST               1 (None)
             30 IMPORT_NAME              3 (time)
             32 STORE_NAME               3 (time)
             34 LOAD_CONST               0 (0)
             36 LOAD_CONST               1 (None)
             38 IMPORT_NAME              4 (json)
             40 STORE_NAME               4 (json)
             42 LOAD_CONST               0 (0)
             44 LOAD_CONST               1 (None)
             46 IMPORT_NAME              5 (subprocess)
             48 STORE_NAME               5 (subprocess)
             50 LOAD_CONST               0 (0)
             52 LOAD_CONST               1 (None)
             54 IMPORT_NAME              6 (platform)
             56 STORE_NAME               6 (platform)

  4          58 LOAD_CONST               0 (0)
             60 LOAD_CONST               1 (None)
             62 IMPORT_NAME              7 (requests)
             64 STORE_NAME               7 (requests)
             66 LOAD_CONST               0 (0)
             68 LOAD_CONST               1 (None)
             70 IMPORT_NAME              8 (bs4)
             72 STORE_NAME               8 (bs4)
             74 LOAD_CONST               0 (0)
             76 LOAD_CONST               1 (None)
             78 IMPORT_NAME              9 (string)
             80 STORE_NAME               9 (string)
             82 LOAD_CONST               0 (0)
             84 LOAD_CONST               1 (None)
             86 IMPORT_NAME             10 (hashlib)
             88 STORE_NAME              10 (hashlib)

  5          90 LOAD_CONST               0 (0)
             92 LOAD_CONST               1 (None)
             94 IMPORT_NAME             11 (faker)
             96 STORE_NAME              11 (faker)
             98 LOAD_CONST               0 (0)
            100 LOAD_CONST               1 (None)
            102 IMPORT_NAME             12 (fake_email)
            104 STORE_NAME              12 (fake_email)
            106 LOAD_CONST               0 (0)
            108 LOAD_CONST               1 (None)
            110 IMPORT_NAME             13 (random)
            112 STORE_NAME              13 (random)

  6         114 LOAD_CONST               0 (0)
            116 LOAD_CONST               2 (('Faker',))
            118 IMPORT_NAME             11 (faker)
            120 IMPORT_FROM             14 (Faker)
            122 STORE_NAME              14 (Faker)
            124 POP_TOP

  7         126 LOAD_CONST               0 (0)
            128 LOAD_CONST               3 (('BeautifulSoup',))
            130 IMPORT_NAME              8 (bs4)
            132 IMPORT_FROM             15 (BeautifulSoup)
            134 STORE_NAME              15 (BeautifulSoup)
            136 POP_TOP

  8         138 LOAD_CONST               0 (0)
            140 LOAD_CONST               3 (('BeautifulSoup',))
            142 IMPORT_NAME              8 (bs4)
            144 IMPORT_FROM             15 (BeautifulSoup)
            146 STORE_NAME              16 (parse)
            148 POP_TOP

  9         150 LOAD_CONST               0 (0)
            152 LOAD_CONST               3 (('BeautifulSoup',))
            154 IMPORT_NAME              8 (bs4)
            156 IMPORT_FROM             15 (BeautifulSoup)
            158 STORE_NAME              17 (par)
            160 POP_TOP

 11         162 PUSH_NULL
            164 LOAD_NAME                0 (os)
            166 LOAD_ATTR               36 (system)
            186 LOAD_CONST               4 ('clear')
            188 CALL                     1
            196 POP_TOP

 12         198 PUSH_NULL
            200 LOAD_NAME               19 (print)
            202 LOAD_CONST               5 ('\x1b[1;34m────────────────────────────────────────────────────────\x1b[1;37m')
            204 CALL                     1
            212 POP_TOP

 13         214 PUSH_NULL
            216 LOAD_NAME               19 (print)
            218 LOAD_CONST               6 ('INSTALL MODULES...\nIT WILL TAKE SOME SECONDS...')
            220 CALL                     1
            228 POP_TOP

 14         230 PUSH_NULL
            232 LOAD_NAME               19 (print)
            234 LOAD_CONST               7 ('\x1b[1;34m────────────────────────────────────────────────────────\x1b[1;32m')
            236 CALL                     1
            244 POP_TOP

 15         246 PUSH_NULL
            248 LOAD_NAME                0 (os)
            250 LOAD_ATTR               36 (system)
            270 LOAD_CONST               8 ('pip install httplib2')
            272 CALL                     1
            280 POP_TOP

 16         282 PUSH_NULL
            284 LOAD_NAME                0 (os)
            286 LOAD_ATTR               36 (system)
            306 LOAD_CONST               9 ('pip install httpx')
            308 CALL                     1
            316 POP_TOP

 17         318 PUSH_NULL
            320 LOAD_NAME                0 (os)
            322 LOAD_ATTR               36 (system)
            342 LOAD_CONST              10 ('pip install requests rich')
            344 CALL                     1
            352 POP_TOP

 18         354 PUSH_NULL
            356 LOAD_NAME                0 (os)
            358 LOAD_ATTR               36 (system)
            378 LOAD_CONST              11 ('pip install requests')
            380 CALL                     1
            388 POP_TOP

 19         390 PUSH_NULL
            392 LOAD_NAME                0 (os)
            394 LOAD_ATTR               36 (system)
            414 LOAD_CONST              12 ('pip install mechanize')
            416 CALL                     1
            424 POP_TOP

 20         426 PUSH_NULL
            428 LOAD_NAME                0 (os)
            430 LOAD_ATTR               36 (system)
            450 LOAD_CONST              13 ('pip install bs4 httpx')
            452 CALL                     1
            460 POP_TOP

 21         462 PUSH_NULL
            464 LOAD_NAME                0 (os)
            466 LOAD_ATTR               36 (system)
            486 LOAD_CONST              14 ('pip install pycurl')
            488 CALL                     1
            496 POP_TOP

 22         498 PUSH_NULL
            500 LOAD_NAME                0 (os)
            502 LOAD_ATTR               36 (system)
            522 LOAD_CONST               4 ('clear')
            524 CALL                     1
            532 POP_TOP

 23         534 PUSH_NULL
            536 LOAD_NAME               19 (print)
            538 LOAD_CONST              15 ('             \x1b[38;5;46m WELCOME TO SAMEER TOOLS          ')
            540 CALL                     1
            548 POP_TOP

 24         550 PUSH_NULL
            552 LOAD_NAME                3 (time)
            554 LOAD_ATTR               40 (sleep)
            574 LOAD_CONST              16 (5)
            576 CALL                     1
            584 POP_TOP

 26         586 LOAD_CONST              17 (<code object load_proxies at 0x7f4b06e8e5b0, file " ", line 26>)
            588 MAKE_FUNCTION            0
            590 STORE_NAME              21 (load_proxies)

 36         592 PUSH_NULL
            594 LOAD_NAME               21 (load_proxies)
            596 CALL                     0
            604 STORE_NAME              22 (proxies_list)

 38         606 LOAD_CONST              18 (<code object get_random_proxy at 0x7f4b06bb3110, file " ", line 38>)
            608 MAKE_FUNCTION            0
            610 STORE_NAME              23 (get_random_proxy)

 43         612 PUSH_NULL
            614 LOAD_NAME               23 (get_random_proxy)
            616 CALL                     0
            624 STORE_NAME              24 (proxies)

 45         626 LOAD_CONST              19 ('\x1b[8;102m')
            628 STORE_NAME              25 (gggg)

 46         630 LOAD_CONST              20 ('\x1b[8;101m')
            632 STORE_NAME              26 (rrrr)

 47         634 LOAD_CONST              21 ('\x1b[32;101m')
            636 STORE_NAME              27 (rrrrrrrr)

 48         638 LOAD_CONST              22 ('\x1b[1;30m')
            640 STORE_NAME              28 (q)

 49         642 LOAD_CONST              23 ('\x1b[1;31m')
            644 STORE_NAME              29 (w)

 50         646 LOAD_CONST              24 ('\x1b[1;32m')
            648 STORE_NAME              30 (e)

 51         650 LOAD_CONST              25 ('\x1b[1;33m')
            652 STORE_NAME              31 (r)

 52         654 LOAD_CONST              26 ('\x1b[1;34m')
            656 STORE_NAME              32 (t)

 53         658 LOAD_CONST              27 ('\x1b[1;35m')
            660 STORE_NAME              33 (y)

 54         662 LOAD_CONST              28 ('\x1b[1;36m')
            664 STORE_NAME              34 (u)

 55         666 LOAD_CONST              29 ('\x1b[1;37m')
            668 STORE_NAME              35 (i)

 56         670 LOAD_CONST              30 ('\x1b[1;97m')
            672 STORE_NAME              36 (P)

 57         674 LOAD_CONST              25 ('\x1b[1;33m')
            676 STORE_NAME              37 (M)

 58         678 LOAD_CONST              24 ('\x1b[1;32m')
            680 STORE_NAME              38 (H)

 59         682 LOAD_CONST              30 ('\x1b[1;97m')
            684 STORE_NAME              39 (K)

 60         686 LOAD_CONST              31 ('\x1b[1;96m')
            688 STORE_NAME              40 (B)

 61         690 LOAD_CONST              32 ('\x1b[1;95m')
            692 STORE_NAME              41 (U)

 62         694 LOAD_CONST              30 ('\x1b[1;97m')
            696 STORE_NAME              42 (O)

 63         698 LOAD_CONST              33 ('\x1b[38;5;246m')
            700 STORE_NAME              43 (R)

 64         702 LOAD_CONST              34 ('\x1b[0m')
            704 STORE_NAME              44 (N)

 65         706 LOAD_NAME               36 (P)
            708 LOAD_NAME               37 (M)
            710 LOAD_NAME               38 (H)
            712 LOAD_NAME               39 (K)
            714 LOAD_NAME               40 (B)
            716 LOAD_NAME               41 (U)
            718 LOAD_NAME               42 (O)
            720 LOAD_NAME               44 (N)
            722 LOAD_NAME               43 (R)
            724 BUILD_LIST               9
            726 STORE_NAME              45 (my_color)

 66         728 PUSH_NULL
            730 LOAD_NAME                7 (requests)
            732 LOAD_ATTR               92 (Session)
            752 CALL                     0
            760 STORE_NAME              47 (ssn)

 67         762 PUSH_NULL
            764 LOAD_NAME               13 (random)
            766 LOAD_ATTR               96 (choice)
            786 LOAD_NAME               36 (P)
            788 LOAD_NAME               37 (M)
            790 LOAD_NAME               38 (H)
            792 LOAD_NAME               39 (K)
            794 LOAD_NAME               40 (B)
            796 LOAD_NAME               41 (U)
            798 LOAD_NAME               42 (O)
            800 LOAD_NAME               44 (N)
            802 LOAD_NAME               43 (R)
            804 BUILD_LIST               9
            806 CALL                     1
            814 STORE_NAME              49 (boos)

 68         816 LOAD_CONST              35 ('\x1b[38;5;196m')
            818 STORE_NAME              50 (orange)
            820 LOAD_CONST              36 ('\x1b[38;5;208m')
            822 STORE_NAME              51 (yellow)
            824 LOAD_CONST              22 ('\x1b[1;30m')
            826 STORE_NAME              52 (black)
            828 LOAD_CONST              37 ('\x1b[38;5;160m')
            830 STORE_NAME              53 (red)
            832 LOAD_CONST              38 ('\x1b[38;5;46m')
            834 STORE_NAME              54 (green)
            836 LOAD_CONST              25 ('\x1b[1;33m')
            838 STORE_NAME              55 (yelloww)
            840 LOAD_CONST              39 ('\x1b[38;5;6m')
            842 STORE_NAME              56 (blue)
            844 LOAD_CONST              27 ('\x1b[1;35m')
            846 STORE_NAME              57 (purple)
            848 LOAD_CONST              28 ('\x1b[1;36m')
            850 STORE_NAME              58 (cyan)
            852 LOAD_CONST              29 ('\x1b[1;37m')
            854 STORE_NAME              59 (white)
            856 LOAD_CONST              40 ('\x1b[1;47m')
            858 STORE_NAME              60 (faltu)
            860 LOAD_CONST              41 ('\x1b[1;0m')
            862 STORE_NAME              61 (pvt)
            864 LOAD_CONST              42 ('\x1b[38;5;154m')
            866 STORE_NAME              62 (gren)
            868 LOAD_CONST              24 ('\x1b[1;32m')
            870 STORE_NAME              63 (gas)

 69         872 PUSH_NULL
            874 LOAD_NAME               13 (random)
            876 LOAD_ATTR               96 (choice)
            896 BUILD_LIST               0
            898 LOAD_CONST              43 (('\x1b[38;5;196m', '\x1b[38;5;208m', '\x1b[1;30m', '\x1b[38;5;160m', '\x1b[38;5;46m', '\x1b[1;33m', '\x1b[38;5;6m', '\x1b[1;35m', '\x1b[1;36m', '\x1b[1;37m'))
            900 LIST_EXTEND              1
            902 CALL                     1
            910 STORE_NAME              64 (abir)

 70         912 LOAD_NAME               59 (white)
            914 LOAD_NAME               56 (blue)
            916 LOAD_NAME               54 (green)
            918 BUILD_LIST               3
            920 STORE_NAME              45 (my_color)
            922 PUSH_NULL
            924 LOAD_NAME               13 (random)
            926 LOAD_ATTR               96 (choice)
            946 LOAD_NAME               45 (my_color)
            948 CALL                     1
            956 STORE_NAME              65 (warna)

 72         958 LOAD_CONST               0 (0)
            960 LOAD_CONST              44 (('UserAgent',))
            962 IMPORT_NAME             66 (fake_useragent)
            964 IMPORT_FROM             67 (UserAgent)
            966 STORE_NAME              67 (UserAgent)
            968 POP_TOP

 73         970 PUSH_NULL
            972 LOAD_NAME               67 (UserAgent)
            974 CALL                     0
            982 STORE_NAME              68 (ua)

 75         984 LOAD_CONST              45 (<code object generate_user_agent at 0x5558ae27b4c0, file " ", line 75>)
            986 MAKE_FUNCTION            0
            988 STORE_NAME              69 (generate_user_agent)

100         990 LOAD_CONST              46 (<code object W_ueragent at 0x5558ae160b60, file " ", line 100>)
            992 MAKE_FUNCTION            0
            994 STORE_NAME              70 (W_ueragent)

118         996 LOAD_CONST              47 (<code object user_agent at 0x5558ae14a760, file " ", line 118>)
            998 MAKE_FUNCTION            0
           1000 STORE_NAME              71 (user_agent)

130        1002 LOAD_CONST              48 (<code object fake_philippines at 0x7f4b06ecfa60, file " ", line 130>)
           1004 MAKE_FUNCTION            0
           1006 STORE_NAME              72 (fake_philippines)

135        1008 LOAD_CONST              49 (<code object fake_indonesia at 0x7f4b06be9330, file " ", line 135>)
           1010 MAKE_FUNCTION            0
           1012 STORE_NAME              73 (fake_indonesia)

140        1014 LOAD_CONST              50 (<code object fake_vietnamese at 0x7f4b06be9460, file " ", line 140>)
           1016 MAKE_FUNCTION            0
           1018 STORE_NAME              74 (fake_vietnamese)

145        1020 LOAD_CONST              51 (<code object extractor at 0x7f4b06ee2dc0, file " ", line 145>)
           1022 MAKE_FUNCTION            0
           1024 STORE_NAME              75 (extractor)

158        1026 LOAD_CONST              52 (<code object lock_checker at 0x7f4b06bbdbc0, file " ", line 158>)
           1028 MAKE_FUNCTION            0
           1030 STORE_NAME              76 (lock_checker)

169        1032 LOAD_CONST              53 (<code object generate_random_string at 0x7f4b06bbd3e0, file " ", line 169>)
           1034 MAKE_FUNCTION            0
           1036 STORE_NAME              77 (generate_random_string)

172        1038 LOAD_CONST              54 ('/sdcard/AUTO_CREATE_SAMEER')
           1040 STORE_NAME              78 (folder_path)

173        1042 NOP

174        1044 PUSH_NULL
           1046 LOAD_NAME                0 (os)
           1048 LOAD_ATTR              158 (makedirs)
           1068 LOAD_NAME               78 (folder_path)
           1070 LOAD_CONST              55 (True)
           1072 KW_NAMES                56 (('exist_ok',))
           1074 CALL                     2
           1082 POP_TOP

178     >> 1084 PUSH_NULL
           1086 LOAD_NAME                5 (subprocess)
           1088 LOAD_ATTR              160 (check_output)
           1108 LOAD_CONST              57 ('getprop gsm.operator.alpha')
           1110 LOAD_CONST              55 (True)
           1112 KW_NAMES                58 (('shell',))
           1114 CALL                     2
           1122 LOAD_ATTR              163 (NULL|self + decode)
           1142 LOAD_CONST              59 ('utf-8')
           1144 CALL                     1
           1152 LOAD_ATTR              165 (NULL|self + replace)
           1172 LOAD_CONST              60 ('\n')
           1174 LOAD_CONST              61 ('')
           1176 CALL                     2
           1184 LOAD_ATTR              165 (NULL|self + replace)
           1204 LOAD_CONST              62 (',')
           1206 LOAD_CONST              63 ('|')
           1208 CALL                     2
           1216 STORE_NAME              83 (___sim___)

179        1218 PUSH_NULL
           1220 LOAD_NAME                5 (subprocess)
           1222 LOAD_ATTR              160 (check_output)
           1242 LOAD_CONST              64 ('getprop ro.product.brand')
           1244 LOAD_CONST              55 (True)
           1246 KW_NAMES                58 (('shell',))
           1248 CALL                     2
           1256 LOAD_ATTR              163 (NULL|self + decode)
           1276 LOAD_CONST              59 ('utf-8')
           1278 CALL                     1
           1286 LOAD_ATTR              165 (NULL|self + replace)
           1306 LOAD_CONST              60 ('\n')
           1308 LOAD_CONST              61 ('')
           1310 CALL                     2
           1318 STORE_NAME              84 (___brand___)

180        1320 PUSH_NULL
           1322 LOAD_NAME                6 (platform)
           1324 LOAD_ATTR              170 (architecture)
           1344 CALL                     0
           1352 LOAD_CONST               0 (0)
           1354 BINARY_SUBSCR
           1358 STORE_NAME              86 (___bit___)

181        1360 PUSH_NULL
           1362 LOAD_NAME                7 (requests)
           1364 LOAD_ATTR              174 (get)
           1384 LOAD_CONST              65 ('http://ip-api.com/json/')
           1386 CALL                     1
           1394 LOAD_ATTR                9 (NULL|self + json)
           1414 CALL                     0
           1422 LOAD_CONST              66 ('country')
           1424 BINARY_SUBSCR
           1428 STORE_NAME              88 (___ccc___)

183        1430 LOAD_CONST              67 (<code object p at 0x7f4b06ba4c70, file " ", line 183>)
           1432 MAKE_FUNCTION            0
           1434 STORE_NAME              89 (p)

186        1436 LOAD_CONST              68 ('\x1b[1;32mV/1.1')
           1438 STORE_NAME              90 (____Version____)

188        1440 LOAD_CONST              69 ('\x1b[1;32m\n         \n   _____         __  __ ______ ______ _____  \n  / ____|  /\\   |  \\/  |  ____|  ____|  __ \\ \n | (___   /  \\  | \\  / | |__  | |__  | |__) |\n  \\___ \\ / /\\ \\ | |\\/| |  __| |  __| |  _  / \n  ____) / ____ \\| |  | | |____| |____| | \\ \\ \n |_____/_/    \\_\\_|  |_|______|______|_|  \\_                                             \n                                             \n\x1b[1;34m────────────────────────────────────────────────────────\n \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] OWNER   : SAMEER XD\n \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] TELEGRAM : https://t.me/sameer_tricks\n \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] TOOLS    : AUTO CREATE FACEBOOK\n\x1b[1;34m────────────────────────────────────────────────────────\n \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] LOCATION : ')

203        1442 LOAD_NAME               88 (___ccc___)
           1444 FORMAT_VALUE             0
           1446 LOAD_CONST              70 ('\n \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] DEVICE   : ')

204        1448 LOAD_NAME               84 (___brand___)
           1450 FORMAT_VALUE             0
           1452 LOAD_CONST              71 ('\n \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] BIT      : ')

205        1454 LOAD_NAME               86 (___bit___)
           1456 FORMAT_VALUE             0
           1458 LOAD_CONST              72 ('\n \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] SIM SLOT : ')

206        1460 LOAD_NAME               83 (___sim___)
           1462 FORMAT_VALUE             0
           1464 LOAD_CONST              73 ('\n\x1b[1;34m────────────────────────────────────────────────────────')

188        1466 BUILD_STRING             9
           1468 STORE_NAME              91 (logo)

208        1470 PUSH_NULL
           1472 LOAD_NAME                0 (os)
           1474 LOAD_ATTR               36 (system)
           1494 LOAD_CONST              74 ('xdg-open https://t.me/sameer_tricks')
           1496 CALL                     1
           1504 POP_TOP

210        1506 LOAD_CONST              75 (<code object linex at 0x7f4b06ba4b90, file " ", line 210>)
           1508 MAKE_FUNCTION            0
           1510 STORE_NAME              92 (linex)

213        1512 LOAD_CONST              76 (<code object clear at 0x7f4b06bb3550, file " ", line 213>)
           1514 MAKE_FUNCTION            0
           1516 STORE_NAME              93 (clear)

217        1518 LOAD_CONST               0 (0)
           1520 STORE_NAME              94 (loop)

218        1522 LOAD_CONST               0 (0)
           1524 STORE_NAME              95 (lim)

219        1526 LOAD_CONST               0 (0)
           1528 STORE_NAME              96 (tp)

220        1530 LOAD_CONST               0 (0)
           1532 STORE_NAME              97 (cnt)

221        1534 BUILD_LIST               0
           1536 STORE_NAME              98 (ok)

222        1538 BUILD_LIST               0
           1540 STORE_NAME              99 (cp)

223        1542 LOAD_CONST               0 (0)
           1544 STORE_GLOBAL           100 (cps)

224        1546 LOAD_CONST               0 (0)
           1548 STORE_GLOBAL           101 (oks)

225        1550 LOAD_CONST               0 (0)
           1552 STORE_NAME             102 (died)

226        1554 LOAD_CONST               0 (0)
           1556 STORE_NAME             103 (live)

227        1558 BUILD_LIST               0
           1560 STORE_NAME             104 (uid)

229        1562 LOAD_CONST              77 (<code object menu at 0x7f4b06ec32f0, file " ", line 229>)
           1564 MAKE_FUNCTION            0
           1566 STORE_NAME             105 (menu)

244        1568 LOAD_CONST              78 (<code object method at 0x7f4b06bd92e0, file " ", line 244>)
           1570 MAKE_FUNCTION            0
           1572 STORE_NAME             106 (method)

255        1574 LOAD_CONST              79 (<code object cvt at 0x5558ae2731a0, file " ", line 255>)
           1576 MAKE_FUNCTION            0
           1578 STORE_NAME             107 (cvt)

262        1580 LOAD_CONST              83 (('return', None))
           1582 LOAD_CONST              80 (<code object auto_create_fb_method_1_ at 0x5558ae284740, file " ", line 262>)
           1584 MAKE_FUNCTION            4 (annotations)
           1586 STORE_NAME             108 (auto_create_fb_method_1_)

402        1588 LOAD_CONST              83 (('return', None))
           1590 LOAD_CONST              81 (<code object auto_create_fb_method_2_ at 0x5558ae286820, file " ", line 402>)
           1592 MAKE_FUNCTION            4 (annotations)
           1594 STORE_NAME             109 (auto_create_fb_method_2_)

481        1596 LOAD_NAME              110 (__name__)
           1598 LOAD_CONST              82 ('__main__')
           1600 COMPARE_OP              40 (==)
           1604 POP_JUMP_IF_FALSE        8 (to 1622)

482        1606 PUSH_NULL
           1608 LOAD_NAME              105 (menu)
           1610 CALL                     0
           1618 POP_TOP
           1620 RETURN_CONST             1 (None)

481     >> 1622 RETURN_CONST             1 (None)
        >> 1624 PUSH_EXC_INFO

175        1626 POP_TOP

176        1628 POP_EXCEPT
           1630 EXTENDED_ARG             1
           1632 JUMP_BACKWARD          275 (to 1084)
        >> 1634 COPY                     3
           1636 POP_EXCEPT
           1638 RERAISE                  1
ExceptionTable:
  1044 to 1082 -> 1624 [0]
  1624 to 1626 -> 1634 [1] lasti

Disassembly of <code object load_proxies at 0x7f4b06e8e5b0, file " ", line 26>:
 26           0 RESUME                   0

 27           2 LOAD_CONST               1 ('https://raw.githubusercontent.com/ERRORDEATH-403/PROXY/main/http.txt')
              4 LOAD_CONST               2 ('https://raw.githubusercontent.com/ERRORDEATH-403/PROXY/main/http_proxies.txt')
              6 BUILD_LIST               2
              8 STORE_FAST               0 (proxy_url)

 28          10 NOP

 29          12 LOAD_GLOBAL              1 (NULL + requests)
             22 LOAD_ATTR                2 (get)
             42 LOAD_FAST                0 (proxy_url)
             44 CALL                     1
             52 STORE_FAST               1 (response)

 30          54 LOAD_FAST                1 (response)
             56 LOAD_ATTR                4 (status_code)
             76 LOAD_CONST               3 (200)
             78 COMPARE_OP              40 (==)
             82 POP_JUMP_IF_FALSE       54 (to 192)

 31          84 LOAD_FAST                1 (response)
             86 LOAD_ATTR                6 (text)
            106 LOAD_ATTR                9 (NULL|self + splitlines)
            126 CALL                     0
            134 GET_ITER
            136 LOAD_FAST_AND_CLEAR      2 (proxy)
            138 SWAP                     2
            140 BUILD_LIST               0
            142 SWAP                     2
        >>  144 FOR_ITER                18 (to 184)
            148 STORE_FAST               2 (proxy)
            150 LOAD_FAST                2 (proxy)
            152 LOAD_ATTR               11 (NULL|self + strip)
            172 CALL                     0
            180 LIST_APPEND              2
            182 JUMP_BACKWARD           20 (to 144)
        >>  184 END_FOR
            186 SWAP                     2
            188 STORE_FAST               2 (proxy)
            190 RETURN_VALUE

 30     >>  192 NOP

 34         194 BUILD_LIST               0
            196 RETURN_VALUE
        >>  198 SWAP                     2
            200 POP_TOP

 31         202 SWAP                     2
            204 STORE_FAST               2 (proxy)
            206 RERAISE                  0
        >>  208 PUSH_EXC_INFO

 32         210 LOAD_GLOBAL              0 (requests)
            220 LOAD_ATTR               12 (exceptions)
            240 LOAD_ATTR               14 (RequestException)
            260 CHECK_EXC_MATCH
            262 POP_JUMP_IF_FALSE        4 (to 272)
            264 POP_TOP

 33         266 POP_EXCEPT

 34         268 BUILD_LIST               0
            270 RETURN_VALUE

 32     >>  272 RERAISE                  0
        >>  274 COPY                     3
            276 POP_EXCEPT
            278 RERAISE                  1
ExceptionTable:
  12 to 138 -> 208 [0]
  140 to 184 -> 198 [2]
  186 to 188 -> 208 [0]
  198 to 206 -> 208 [0]
  208 to 264 -> 274 [1] lasti
  272 to 272 -> 274 [1] lasti

Disassembly of <code object get_random_proxy at 0x7f4b06bb3110, file " ", line 38>:
 38           0 RESUME                   0

 39           2 LOAD_GLOBAL              0 (proxies_list)
             12 POP_JUMP_IF_FALSE       27 (to 68)

 40          14 LOAD_CONST               1 ('http')
             16 LOAD_GLOBAL              3 (NULL + random)
             26 LOAD_ATTR                4 (choice)
             46 LOAD_GLOBAL              0 (proxies_list)
             56 CALL                     1
             64 BUILD_MAP                1
             66 RETURN_VALUE

 41     >>   68 RETURN_CONST             0 (None)

Disassembly of <code object generate_user_agent at 0x5558ae27b4c0, file " ", line 75>:
 75           0 RESUME                   0

 76           2 BUILD_LIST               0
              4 LOAD_CONST               1 (('9', '10', '11', '12', '13'))
              6 LIST_EXTEND              1
              8 STORE_FAST               0 (android_versions)

 77          10 BUILD_LIST               0
             12 LOAD_CONST               2 (('Infinix X682C', 'Redmi Note 9 Pro', 'V2111 Build/SP1A.210812.003', 'HLK-AL00 Build/HONORHLK-AL00', 'ASUS_Z01QD', 'Redmi 4A Build/MMB29M'))
             14 LIST_EXTEND              1
             16 STORE_FAST               1 (devices)

 82          18 LOAD_CONST               3 ('AppleWebKit/537.36 (KHTML, like Gecko) Chrome/')

 83          20 LOAD_CONST               4 ('AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/9.2 Chrome/')

 81          22 BUILD_LIST               2
             24 STORE_FAST               2 (browser_engines)

 85          26 LOAD_CONST               5 ('Mobile Safari/537.36')
             28 LOAD_CONST               6 ('UCBrowser/11.4.8.1012 Mobile Safari/537.36')
             30 BUILD_LIST               2
             32 STORE_FAST               3 (browsers)

 86          34 LOAD_CONST               7 ('Mozilla/5.0 (Linux; Android')
             36 STORE_FAST               4 (aa)

 87          38 LOAD_GLOBAL              1 (NULL + random)
             48 LOAD_ATTR                2 (choice)
             68 LOAD_FAST                0 (android_versions)
             70 CALL                     1
             78 STORE_FAST               5 (b)

 88          80 LOAD_GLOBAL              1 (NULL + random)
             90 LOAD_ATTR                2 (choice)
            110 LOAD_FAST                1 (devices)
            112 CALL                     1
            120 STORE_FAST               6 (c)

 89         122 LOAD_GLOBAL              1 (NULL + random)
            132 LOAD_ATTR                2 (choice)
            152 LOAD_CONST               8 ('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
            154 CALL                     1
            162 STORE_FAST               7 (d)

 90         164 LOAD_GLOBAL              1 (NULL + random)
            174 LOAD_ATTR                4 (randint)
            194 LOAD_CONST               9 (1)
            196 LOAD_CONST              10 (999)
            198 CALL                     2
            206 STORE_FAST               8 (e)

 91         208 LOAD_GLOBAL              1 (NULL + random)
            218 LOAD_ATTR                2 (choice)
            238 LOAD_CONST               8 ('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
            240 CALL                     1
            248 STORE_FAST               9 (f)

 92         250 LOAD_GLOBAL              1 (NULL + random)
            260 LOAD_ATTR                2 (choice)
            280 LOAD_FAST                2 (browser_engines)
            282 CALL                     1
            290 STORE_FAST              10 (g)

 93         292 LOAD_GLOBAL              1 (NULL + random)
            302 LOAD_ATTR                4 (randint)
            322 LOAD_CONST              11 (80)
            324 LOAD_CONST              12 (114)
            326 CALL                     2
            334 STORE_FAST              11 (h)

 94         336 LOAD_CONST              13 ('0')
            338 STORE_FAST              12 (i)

 95         340 LOAD_GLOBAL              1 (NULL + random)
            350 LOAD_ATTR                4 (randint)
            370 LOAD_CONST              14 (4200)
            372 LOAD_CONST              15 (5900)
            374 CALL                     2
            382 STORE_FAST              13 (j)

 96         384 LOAD_GLOBAL              1 (NULL + random)
            394 LOAD_ATTR                4 (randint)
            414 LOAD_CONST              16 (40)
            416 LOAD_CONST              17 (150)
            418 CALL                     2
            426 STORE_FAST              14 (k)

 97         428 LOAD_GLOBAL              1 (NULL + random)
            438 LOAD_ATTR                2 (choice)
            458 LOAD_FAST                3 (browsers)
            460 CALL                     1
            468 STORE_FAST              15 (l)

 98         470 LOAD_FAST                4 (aa)
            472 FORMAT_VALUE             0
            474 LOAD_CONST              18 (' ')
            476 LOAD_FAST                5 (b)
            478 FORMAT_VALUE             0
            480 LOAD_CONST              19 ('; ')
            482 LOAD_FAST                6 (c)
            484 FORMAT_VALUE             0
            486 LOAD_FAST                7 (d)
            488 FORMAT_VALUE             0
            490 LOAD_FAST                8 (e)
            492 FORMAT_VALUE             0
            494 LOAD_FAST                9 (f)
            496 FORMAT_VALUE             0
            498 LOAD_CONST              20 (') ')
            500 LOAD_FAST               10 (g)
            502 FORMAT_VALUE             0
            504 LOAD_FAST               11 (h)
            506 FORMAT_VALUE             0
            508 LOAD_CONST              21 ('.')
            510 LOAD_FAST               12 (i)
            512 FORMAT_VALUE             0
            514 LOAD_CONST              21 ('.')
            516 LOAD_FAST               13 (j)
            518 FORMAT_VALUE             0
            520 LOAD_CONST              21 ('.')
            522 LOAD_FAST               14 (k)
            524 FORMAT_VALUE             0
            526 LOAD_CONST              18 (' ')
            528 LOAD_FAST               15 (l)
            530 FORMAT_VALUE             0
            532 BUILD_STRING            19
            534 RETURN_VALUE

Disassembly of <code object W_ueragent at 0x5558ae160b60, file " ", line 100>:
100           0 RESUME                   0

101           2 BUILD_LIST               0
              4 LOAD_CONST               1 (((80, 3987, 163), (90, 4430, 212), (100, 4896, 127)))
              6 LIST_EXTEND              1
              8 STORE_FAST               0 (chrome_versions)

102          10 BUILD_LIST               0
             12 LOAD_CONST               2 (((537, 36), (537, 36), (537, 36)))
             14 LIST_EXTEND              1
             16 STORE_FAST               1 (webkit_versions)

103          18 LOAD_CONST               3 (500)
             20 LOAD_CONST               4 (600)
             22 BUILD_LIST               2
             24 STORE_FAST               2 (safari_versions)

104          26 BUILD_LIST               0
             28 LOAD_CONST               5 (((10, 0), (10, 1), (11, 0)))
             30 LIST_EXTEND              1
             32 STORE_FAST               3 (windows_versions)

105          34 LOAD_GLOBAL              1 (NULL + random)
             44 LOAD_ATTR                2 (choice)
             64 LOAD_FAST                0 (chrome_versions)
             66 CALL                     1
             74 STORE_FAST               4 (chrome_version)

106          76 LOAD_GLOBAL              1 (NULL + random)
             86 LOAD_ATTR                2 (choice)
            106 LOAD_FAST                1 (webkit_versions)
            108 CALL                     1
            116 STORE_FAST               5 (webkit_version)

107         118 LOAD_GLOBAL              1 (NULL + random)
            128 LOAD_ATTR                2 (choice)
            148 LOAD_FAST                2 (safari_versions)
            150 CALL                     1
            158 STORE_FAST               6 (safari_version)

108         160 LOAD_GLOBAL              1 (NULL + random)
            170 LOAD_ATTR                2 (choice)
            190 LOAD_FAST                3 (windows_versions)
            192 CALL                     1
            200 STORE_FAST               7 (windows_version)

109         202 LOAD_GLOBAL              1 (NULL + random)
            212 LOAD_ATTR                2 (choice)
            232 LOAD_CONST               6 (True)
            234 LOAD_CONST               7 (False)
            236 BUILD_LIST               2
            238 CALL                     1
            246 STORE_FAST               8 (is_win64)

110         248 LOAD_FAST                8 (is_win64)
            250 POP_JUMP_IF_FALSE        2 (to 256)
            252 LOAD_CONST               8 ('Win64; x64')
            254 JUMP_FORWARD             1 (to 258)
        >>  256 LOAD_CONST               9 ('WOW64')
        >>  258 STORE_FAST               9 (win64_str)

112         260 LOAD_CONST              10 ('Mozilla/5.0 (Windows NT ')
            262 LOAD_FAST                7 (windows_version)
            264 LOAD_CONST              11 (0)
            266 BINARY_SUBSCR
            270 FORMAT_VALUE             0
            272 LOAD_CONST              12 ('.')
            274 LOAD_FAST                7 (windows_version)
            276 LOAD_CONST              13 (1)
            278 BINARY_SUBSCR
            282 FORMAT_VALUE             0
            284 LOAD_CONST              14 ('; ')
            286 LOAD_FAST                9 (win64_str)
            288 FORMAT_VALUE             0
            290 LOAD_CONST              15 (') AppleWebKit/')

113         292 LOAD_FAST                5 (webkit_version)
            294 LOAD_CONST              11 (0)
            296 BINARY_SUBSCR
            300 FORMAT_VALUE             0
            302 LOAD_CONST              12 ('.')
            304 LOAD_FAST                5 (webkit_version)
            306 LOAD_CONST              13 (1)
            308 BINARY_SUBSCR
            312 FORMAT_VALUE             0
            314 LOAD_CONST              16 (' (KHTML, like Gecko) Chrome/')

114         316 LOAD_FAST                4 (chrome_version)
            318 LOAD_CONST              11 (0)
            320 BINARY_SUBSCR
            324 FORMAT_VALUE             0
            326 LOAD_CONST              12 ('.')
            328 LOAD_FAST                4 (chrome_version)
            330 LOAD_CONST              13 (1)
            332 BINARY_SUBSCR
            336 FORMAT_VALUE             0
            338 LOAD_CONST              12 ('.')
            340 LOAD_FAST                4 (chrome_version)
            342 LOAD_CONST              17 (2)
            344 BINARY_SUBSCR
            348 FORMAT_VALUE             0
            350 LOAD_CONST              18 (' Safari/')
            352 LOAD_FAST                6 (safari_version)
            354 FORMAT_VALUE             0

112         356 BUILD_STRING            18

111         358 STORE_FAST              10 (user_agent)

116         360 LOAD_FAST               10 (user_agent)
            362 RETURN_VALUE

Disassembly of <code object user_agent at 0x5558ae14a760, file " ", line 118>:
118           0 RESUME                   0

119           2 BUILD_LIST               0
              4 LOAD_CONST               1 (('[FBAN/FB4A;FBAV/323.0.0.46.119;FBBV/298672707;FBDM/{density=2.75,width=1080,height=2168};FBLC/ru_RU;FBRV/299927973;FBCR/MTS RUS;FBMF/Xiaomi;FBBD/Redmi;FBDV/Redmi Note 9 Pro;FBSV/10]', '[FBAN/FB4A;FBAV/316.0.0.54.116;FBBV/287519012;FBDM/{density=2.75,width=1080,height=2134};FBLC/cs_CZ;FBRV/289140577;FBCR/O2.CZ;FBMF/Xiaomi;FBBD/Redmi;FBDV/Redmi Note 8 Pro;FBSV/10]', '[FBAN/FB4A;FBAV/305.1.0.40.120;FBBV/272401209;FBDM/{density=2.0,width=720,height=1456};FBLC/it_IT;FBRV/273474118;FBCR/I TIM;FBMF/OPPO;FBBD/OPPO;FBDV/CPH1931;FBSV/10]', '[FBAN/FB4A;FBAV/435.0.0.42.112;FBBV/523162189;FBDM/{density=3.0,width=1080,height=2165};FBLC/it_IT;FBRV/526139383;FBCR/TIM;FBMF/OnePlus;FBBD/OnePlus;FBDV/LE2113;FBSV/13]', '[FBAN/FB4A;FBAV/221.0.0.48.102;FBBV/154683427;FBDM/{density=2.75,width=1080,height=2030};FBLC/en_GB;FBRV/155327069;FBCR/Banglalink;FBMF/Xiaomi;FBBD/xiaomi;FBDV/Redmi Note 5;FBSV/8.1.0]'))
              6 LIST_EXTEND              1
              8 STORE_FAST               0 (devices)

126          10 LOAD_CONST               2 ('[FBAN/FB4A;FBAV/')
             12 LOAD_GLOBAL              1 (NULL + str)
             22 LOAD_GLOBAL              3 (NULL + random)
             32 LOAD_ATTR                4 (randint)
             52 LOAD_CONST               3 (11)
             54 LOAD_CONST               4 (80)
             56 CALL                     2
             64 CALL                     1
             72 BINARY_OP                0 (+)
             76 LOAD_CONST               5 ('.0.0.')
             78 BINARY_OP                0 (+)
             82 LOAD_GLOBAL              1 (NULL + str)
             92 LOAD_GLOBAL              3 (NULL + random)
            102 LOAD_ATTR                4 (randint)
            122 LOAD_CONST               6 (9)
            124 LOAD_CONST               7 (49)
            126 CALL                     2
            134 CALL                     1
            142 BINARY_OP                0 (+)
            146 LOAD_CONST               8 ('.')
            148 BINARY_OP                0 (+)
            152 LOAD_GLOBAL              1 (NULL + str)
            162 LOAD_GLOBAL              3 (NULL + random)
            172 LOAD_ATTR                4 (randint)
            192 LOAD_CONST               3 (11)
            194 LOAD_CONST               9 (77)
            196 CALL                     2
            204 CALL                     1
            212 BINARY_OP                0 (+)
            216 LOAD_CONST              10 (';FBBV/')
            218 BINARY_OP                0 (+)
            222 LOAD_GLOBAL              1 (NULL + str)
            232 LOAD_GLOBAL              3 (NULL + random)
            242 LOAD_ATTR                4 (randint)
            262 LOAD_CONST              11 (11111111)
            264 LOAD_CONST              12 (99999999)
            266 CALL                     2
            274 CALL                     1
            282 BINARY_OP                0 (+)
            286 LOAD_CONST              13 (';')
            288 BINARY_OP                0 (+)
            292 STORE_FAST               1 (prefix)

127         294 LOAD_FAST                1 (prefix)
            296 LOAD_GLOBAL              3 (NULL + random)
            306 LOAD_ATTR                6 (choice)
            326 LOAD_FAST                0 (devices)
            328 CALL                     1
            336 BINARY_OP                0 (+)
            340 STORE_FAST               2 (ua)

128         342 LOAD_FAST                2 (ua)
            344 RETURN_VALUE

Disassembly of <code object fake_philippines at 0x7f4b06ecfa60, file " ", line 130>:
130           0 RESUME                   0

131           2 LOAD_GLOBAL              1 (NULL + Faker)
             12 LOAD_CONST               1 ('en_PH')
             14 CALL                     1
             22 LOAD_ATTR                3 (NULL|self + first_name)
             42 CALL                     0
             50 STORE_FAST               0 (first)

132          52 LOAD_GLOBAL              1 (NULL + Faker)
             62 LOAD_CONST               1 ('en_PH')
             64 CALL                     1
             72 LOAD_ATTR                5 (NULL|self + last_name)
             92 CALL                     0
            100 STORE_FAST               1 (last)

133         102 LOAD_FAST                0 (first)
            104 LOAD_FAST                1 (last)
            106 BUILD_TUPLE              2
            108 RETURN_VALUE

Disassembly of <code object fake_indonesia at 0x7f4b06be9330, file " ", line 135>:
135           0 RESUME                   0

136           2 LOAD_GLOBAL              1 (NULL + Faker)
             12 LOAD_CONST               1 ('id_ID')
             14 CALL                     1
             22 LOAD_ATTR                3 (NULL|self + first_name)
             42 CALL                     0
             50 STORE_FAST               0 (first)

137          52 LOAD_GLOBAL              1 (NULL + Faker)
             62 LOAD_CONST               1 ('id_ID')
             64 CALL                     1
             72 LOAD_ATTR                5 (NULL|self + last_name)
             92 CALL                     0
            100 STORE_FAST               1 (last)

138         102 LOAD_FAST                0 (first)
            104 LOAD_FAST                1 (last)
            106 BUILD_TUPLE              2
            108 RETURN_VALUE

Disassembly of <code object fake_vietnamese at 0x7f4b06be9460, file " ", line 140>:
140           0 RESUME                   0

141           2 LOAD_GLOBAL              1 (NULL + Faker)
             12 LOAD_CONST               1 ('vi_VN')
             14 CALL                     1
             22 LOAD_ATTR                3 (NULL|self + first_name)
             42 CALL                     0
             50 STORE_FAST               0 (first)

142          52 LOAD_GLOBAL              1 (NULL + Faker)
             62 LOAD_CONST               1 ('vi_VN')
             64 CALL                     1
             72 LOAD_ATTR                5 (NULL|self + last_name)
             92 CALL                     0
            100 STORE_FAST               1 (last)

143         102 LOAD_FAST                0 (first)
            104 LOAD_FAST                1 (last)
            106 BUILD_TUPLE              2
            108 RETURN_VALUE

Disassembly of <code object extractor at 0x7f4b06ee2dc0, file " ", line 145>:
145           0 RESUME                   0

146           2 NOP

147           4 LOAD_GLOBAL              1 (NULL + BeautifulSoup)
             14 LOAD_FAST                0 (data)
             16 LOAD_CONST               1 ('html.parser')
             18 CALL                     2
             26 STORE_FAST               1 (soup)

148          28 BUILD_MAP                0
             30 STORE_FAST               0 (data)

149          32 LOAD_FAST                1 (soup)
             34 LOAD_ATTR                3 (NULL|self + find_all)
             54 LOAD_CONST               2 ('input')
             56 CALL                     1
             64 GET_ITER
        >>   66 FOR_ITER                44 (to 158)
             70 STORE_FAST               2 (inputs)

150          72 LOAD_FAST                2 (inputs)
             74 LOAD_ATTR                5 (NULL|self + get)
             94 LOAD_CONST               3 ('name')
             96 CALL                     1
            104 STORE_FAST               3 (name)

151         106 LOAD_FAST                2 (inputs)
            108 LOAD_ATTR                5 (NULL|self + get)
            128 LOAD_CONST               4 ('value')
            130 CALL                     1
            138 STORE_FAST               4 (value)

152         140 LOAD_FAST                3 (name)
            142 POP_JUMP_IF_TRUE         1 (to 146)
            144 JUMP_BACKWARD           40 (to 66)

153     >>  146 LOAD_FAST                4 (value)
            148 LOAD_FAST                0 (data)
            150 LOAD_FAST                3 (name)
            152 STORE_SUBSCR
            156 JUMP_BACKWARD           46 (to 66)

149     >>  158 END_FOR

154         160 LOAD_FAST                0 (data)
            162 RETURN_VALUE
        >>  164 PUSH_EXC_INFO

155         166 LOAD_GLOBAL              6 (Exception)
            176 CHECK_EXC_MATCH
            178 POP_JUMP_IF_FALSE       23 (to 226)
            180 STORE_FAST               5 (e)

156         182 LOAD_CONST               5 ('error')
            184 LOAD_GLOBAL              9 (NULL + str)
            194 LOAD_FAST                5 (e)
            196 CALL                     1
            204 BUILD_MAP                1
            206 SWAP                     2
            208 POP_EXCEPT
            210 LOAD_CONST               0 (None)
            212 STORE_FAST               5 (e)
            214 DELETE_FAST              5 (e)
            216 RETURN_VALUE
        >>  218 LOAD_CONST               0 (None)
            220 STORE_FAST               5 (e)
            222 DELETE_FAST              5 (e)
            224 RERAISE                  1

155     >>  226 RERAISE                  0
        >>  228 COPY                     3
            230 POP_EXCEPT
            232 RERAISE                  1
ExceptionTable:
  4 to 142 -> 164 [0]
  146 to 160 -> 164 [0]
  164 to 180 -> 228 [1] lasti
  182 to 204 -> 218 [1] lasti
  206 to 206 -> 228 [1] lasti
  218 to 226 -> 228 [1] lasti

Disassembly of <code object lock_checker at 0x7f4b06bbdbc0, file " ", line 158>:
158           0 RESUME                   0

159           2 NOP

160           4 LOAD_GLOBAL              1 (NULL + requests)
             14 LOAD_ATTR                2 (get)
             34 LOAD_CONST               1 ('https://graph.facebook.com/')
             36 LOAD_FAST                0 (uid)
             38 FORMAT_VALUE             0
             40 LOAD_CONST               2 ('/picture?type=normal')
             42 BUILD_STRING             3
             44 CALL                     1
             52 STORE_FAST               1 (response)

161          54 LOAD_CONST               3 ('Photoshop')
             56 LOAD_FAST                1 (response)
             58 LOAD_ATTR                4 (text)
             78 CONTAINS_OP              0
             80 POP_JUMP_IF_FALSE        1 (to 84)

162          82 RETURN_CONST             4 ('Active')

164     >>   84 RETURN_CONST             5 ('Locked')
        >>   86 PUSH_EXC_INFO

165          88 LOAD_GLOBAL              6 (Exception)
             98 CHECK_EXC_MATCH
            100 POP_JUMP_IF_FALSE       11 (to 124)
            102 STORE_FAST               2 (e)

166         104 NOP

167         106 POP_EXCEPT
            108 LOAD_CONST               0 (None)
            110 STORE_FAST               2 (e)
            112 DELETE_FAST              2 (e)
            114 RETURN_CONST             6 ('Error')
        >>  116 LOAD_CONST               0 (None)
            118 STORE_FAST               2 (e)
            120 DELETE_FAST              2 (e)
            122 RERAISE                  1

165     >>  124 RERAISE                  0
        >>  126 COPY                     3
            128 POP_EXCEPT
            130 RERAISE                  1
ExceptionTable:
  4 to 80 -> 86 [0]
  86 to 102 -> 126 [1] lasti
  104 to 104 -> 116 [1] lasti
  116 to 124 -> 126 [1] lasti

Disassembly of <code object generate_random_string at 0x7f4b06bbd3e0, file " ", line 169>:
169           0 RESUME                   0

170           2 LOAD_CONST               1 ('')
              4 LOAD_ATTR                1 (NULL|self + join)
             24 LOAD_GLOBAL              3 (NULL + random)
             34 LOAD_ATTR                4 (choices)
             54 LOAD_GLOBAL              6 (string)
             64 LOAD_ATTR                8 (ascii_letters)
             84 LOAD_GLOBAL              6 (string)
             94 LOAD_ATTR               10 (digits)
            114 BINARY_OP                0 (+)
            118 LOAD_FAST                0 (length)
            120 KW_NAMES                 2 (('k',))
            122 CALL                     2
            130 CALL                     1
            138 RETURN_VALUE

Disassembly of <code object p at 0x7f4b06ba4c70, file " ", line 183>:
183           0 RESUME                   0

184           2 LOAD_GLOBAL              1 (NULL + print)
             12 LOAD_FAST                0 (x)
             14 CALL                     1
             22 POP_TOP
             24 RETURN_CONST             0 (None)

Disassembly of <code object linex at 0x7f4b06ba4b90, file " ", line 210>:
210           0 RESUME                   0

211           2 LOAD_GLOBAL              1 (NULL + print)
             12 LOAD_CONST               1 ('\x1b[1;34m────────────────────────────────────────────────────────')
             14 CALL                     1
             22 POP_TOP
             24 RETURN_CONST             0 (None)

Disassembly of <code object clear at 0x7f4b06bb3550, file " ", line 213>:
213           0 RESUME                   0

214           2 LOAD_GLOBAL              1 (NULL + os)
             12 LOAD_ATTR                2 (system)
             32 LOAD_CONST               1 ('clear')
             34 CALL                     1
             42 POP_TOP

215          44 LOAD_GLOBAL              5 (NULL + print)
             54 LOAD_GLOBAL              6 (logo)
             64 CALL                     1
             72 POP_TOP
             74 RETURN_CONST             0 (None)

Disassembly of <code object menu at 0x7f4b06ec32f0, file " ", line 229>:
229           0 RESUME                   0

230           2 LOAD_GLOBAL              1 (NULL + clear)
             12 CALL                     0
             20 POP_TOP

231          22 LOAD_GLOBAL              3 (NULL + print)
             32 LOAD_CONST               1 (' \x1b[1;32m[\x1b[1;31m1\x1b[1;32m] AUTO CREATE FB')
             34 CALL                     1
             42 POP_TOP

232          44 LOAD_GLOBAL              3 (NULL + print)
             54 LOAD_CONST               2 (' \x1b[1;32m[\x1b[1;31m0\x1b[1;32m] EXIT ')
             56 CALL                     1
             64 POP_TOP

233          66 LOAD_GLOBAL              5 (NULL + linex)
             76 CALL                     0
             84 POP_TOP

234          86 LOAD_GLOBAL              7 (NULL + input)
             96 LOAD_CONST               3 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] CHOOSE : ')
             98 CALL                     1
            106 STORE_FAST               0 (xd)

235         108 LOAD_FAST                0 (xd)
            110 LOAD_CONST               4 (('1', '01'))
            112 CONTAINS_OP              0
            114 POP_JUMP_IF_FALSE       11 (to 138)

236         116 LOAD_GLOBAL              9 (NULL + method)
            126 CALL                     0
            134 POP_TOP
            136 RETURN_CONST             0 (None)

237     >>  138 LOAD_FAST                0 (xd)
            140 LOAD_CONST               5 (('0', '00'))
            142 CONTAINS_OP              0
            144 POP_JUMP_IF_FALSE       12 (to 170)

238         146 LOAD_GLOBAL             11 (NULL + exit)
            156 LOAD_CONST               6 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] THANKS FOR USE ♥ ')
            158 CALL                     1
            166 POP_TOP
            168 RETURN_CONST             0 (None)

240     >>  170 LOAD_GLOBAL              3 (NULL + print)
            180 LOAD_CONST               7 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] \x1b[1;31mOPTION NOT FOUND IN MENU...')
            182 CALL                     1
            190 POP_TOP

241         192 LOAD_GLOBAL             13 (NULL + time)
            202 LOAD_ATTR               14 (sleep)
            222 LOAD_CONST               8 (1)
            224 CALL                     1
            232 POP_TOP

242         234 LOAD_GLOBAL             17 (NULL + menu)
            244 CALL                     0
            252 POP_TOP
            254 RETURN_CONST             0 (None)

Disassembly of <code object method at 0x7f4b06bd92e0, file " ", line 244>:
244           0 RESUME                   0

245           2 LOAD_GLOBAL              1 (NULL + clear)
             12 CALL                     0
             20 POP_TOP

246          22 LOAD_GLOBAL              3 (NULL + print)
             32 LOAD_CONST               1 (' \x1b[1;32m[\x1b[1;31m1\x1b[1;32m] METHOD 1')
             34 CALL                     1
             42 POP_TOP

247          44 LOAD_GLOBAL              3 (NULL + print)
             54 LOAD_CONST               2 (' \x1b[1;32m[\x1b[1;31m2\x1b[1;32m] METHOD 2')
             56 CALL                     1
             64 POP_TOP

248          66 LOAD_GLOBAL              5 (NULL + linex)
             76 CALL                     0
             84 POP_TOP

249          86 LOAD_GLOBAL              7 (NULL + input)
             96 LOAD_CONST               3 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] CHOOSE : ')
             98 CALL                     1
            106 STORE_FAST               0 (xd)

250         108 LOAD_FAST                0 (xd)
            110 LOAD_CONST               4 (('1', '01'))
            112 CONTAINS_OP              0
            114 POP_JUMP_IF_FALSE       11 (to 138)

251         116 LOAD_GLOBAL              9 (NULL + auto_create_fb_method_1_)
            126 CALL                     0
            134 POP_TOP
            136 RETURN_CONST             0 (None)

252     >>  138 LOAD_FAST                0 (xd)
            140 LOAD_CONST               5 (('2', '02'))
            142 CONTAINS_OP              0
            144 POP_JUMP_IF_FALSE       11 (to 168)

253         146 LOAD_GLOBAL             11 (NULL + auto_create_fb_method_2_)
            156 CALL                     0
            164 POP_TOP
            166 RETURN_CONST             0 (None)

252     >>  168 RETURN_CONST             0 (None)

Disassembly of <code object cvt at 0x5558ae2731a0, file " ", line 255>:
255           0 RESUME                   0

256           2 NOP

257           4 LOAD_FAST                0 (st)
              6 LOAD_CONST               1 ('oks')
              8 COMPARE_OP              40 (==)
             12 POP_JUMP_IF_FALSE       28 (to 70)
             14 LOAD_CONST               2 ('c_user=')
             16 LOAD_FAST                1 (ran)
             18 LOAD_CONST               3 ('c_user')
             20 BINARY_SUBSCR
             24 FORMAT_VALUE             1 (str)
             26 LOAD_CONST               4 (';xs=')
             28 LOAD_FAST                1 (ran)
             30 LOAD_CONST               5 ('xs')
             32 BINARY_SUBSCR
             36 FORMAT_VALUE             1 (str)
             38 LOAD_CONST               6 (';fr=')
             40 LOAD_FAST                1 (ran)
             42 LOAD_CONST               7 ('fr')
             44 BINARY_SUBSCR
             48 FORMAT_VALUE             1 (str)
             50 LOAD_CONST               8 (';datr=')
             52 LOAD_FAST                1 (ran)
             54 LOAD_CONST               9 ('datr')
             56 BINARY_SUBSCR
             60 FORMAT_VALUE             1 (str)
             62 LOAD_CONST              10 (';')
             64 BUILD_STRING             9
             66 STORE_FAST               2 (cookie)
             68 JUMP_FORWARD            26 (to 122)

258     >>   70 LOAD_FAST                0 (st)
             72 LOAD_CONST              11 ('cps')
             74 COMPARE_OP              40 (==)
             78 POP_JUMP_IF_FALSE       21 (to 122)
             80 LOAD_CONST              12 ('checkpoint=')
             82 LOAD_FAST                1 (ran)
             84 LOAD_CONST              13 ('checkpoint')
             86 BINARY_SUBSCR
             90 FORMAT_VALUE             1 (str)
             92 LOAD_CONST               8 (';datr=')
             94 LOAD_FAST                1 (ran)
             96 LOAD_CONST               9 ('datr')
             98 BINARY_SUBSCR
            102 FORMAT_VALUE             1 (str)
            104 LOAD_CONST               6 (';fr=')
            106 LOAD_FAST                1 (ran)
            108 LOAD_CONST               7 ('fr')
            110 BINARY_SUBSCR
            114 FORMAT_VALUE             1 (str)
            116 LOAD_CONST              10 (';')
            118 BUILD_STRING             7
            120 STORE_FAST               2 (cookie)

260     >>  122 LOAD_GLOBAL              5 (NULL + str)
            132 LOAD_FAST_CHECK          2 (cookie)
            134 CALL                     1
            142 RETURN_VALUE
        >>  144 PUSH_EXC_INFO

259         146 LOAD_GLOBAL              0 (Exception)
            156 CHECK_EXC_MATCH
            158 POP_JUMP_IF_FALSE       87 (to 334)
            160 STORE_FAST               3 (e)
            162 LOAD_CONST              14 ('; ')
            164 LOAD_ATTR                3 (NULL|self + join)
            184 LOAD_FAST                1 (ran)
            186 GET_ITER
            188 LOAD_FAST_AND_CLEAR      4 (x)
            190 LOAD_FAST_AND_CLEAR      5 (y)
            192 SWAP                     3
            194 BUILD_LIST               0
            196 SWAP                     2
        >>  198 FOR_ITER                31 (to 264)
            202 UNPACK_SEQUENCE          2
            206 STORE_FAST               4 (x)
            208 STORE_FAST               5 (y)
            210 LOAD_GLOBAL              5 (NULL + str)
            220 LOAD_FAST                4 (x)
            222 CALL                     1
            230 LOAD_CONST              15 ('=')
            232 BINARY_OP                0 (+)
            236 LOAD_GLOBAL              5 (NULL + str)
            246 LOAD_FAST                5 (y)
            248 CALL                     1
            256 BINARY_OP                0 (+)
            260 LIST_APPEND              2
            262 JUMP_BACKWARD           33 (to 198)
        >>  264 END_FOR
            266 JUMP_FORWARD             6 (to 280)
        >>  268 SWAP                     2
            270 POP_TOP
            272 SWAP                     3
            274 STORE_FAST               5 (y)
            276 STORE_FAST               4 (x)
            278 RERAISE                  0
        >>  280 SWAP                     3
            282 STORE_FAST               5 (y)
            284 STORE_FAST               4 (x)
            286 CALL                     1
            294 STORE_FAST               2 (cookie)
            296 POP_EXCEPT
            298 LOAD_CONST               0 (None)
            300 STORE_FAST               3 (e)
            302 DELETE_FAST              3 (e)

260         304 LOAD_GLOBAL              5 (NULL + str)
            314 LOAD_FAST                2 (cookie)
            316 CALL                     1
            324 RETURN_VALUE
        >>  326 LOAD_CONST               0 (None)
            328 STORE_FAST               3 (e)
            330 DELETE_FAST              3 (e)
            332 RERAISE                  1

259     >>  334 RERAISE                  0
        >>  336 COPY                     3
            338 POP_EXCEPT
            340 RERAISE                  1
ExceptionTable:
  4 to 120 -> 144 [0]
  144 to 160 -> 336 [1] lasti
  162 to 192 -> 326 [1] lasti
  194 to 264 -> 268 [6]
  266 to 294 -> 326 [1] lasti
  326 to 334 -> 336 [1] lasti

Disassembly of <code object auto_create_fb_method_1_ at 0x5558ae284740, file " ", line 262>:
262           0 RESUME                   0

263           2 LOAD_GLOBAL              1 (NULL + clear)
             12 CALL                     0
             20 POP_TOP

264          22 LOAD_GLOBAL              3 (NULL + print)
             32 LOAD_CONST               1 (' \x1b[1;32m[\x1b[1;31m1\x1b[1;32m] NAME PHILIPPINE')
             34 CALL                     1
             42 POP_TOP

265          44 LOAD_GLOBAL              3 (NULL + print)
             54 LOAD_CONST               2 (' \x1b[1;32m[\x1b[1;31m2\x1b[1;32m] NAME INDONESIA')
             56 CALL                     1
             64 POP_TOP

266          66 LOAD_GLOBAL              3 (NULL + print)
             76 LOAD_CONST               3 (' \x1b[1;32m[\x1b[1;31m3\x1b[1;32m] NAME VIETNAMESE')
             78 CALL                     1
             86 POP_TOP

267          88 LOAD_GLOBAL              5 (NULL + linex)
             98 CALL                     0
            106 POP_TOP

268         108 LOAD_GLOBAL              7 (NULL + input)
            118 LOAD_CONST               4 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] CHOOSE : ')
            120 CALL                     1
            128 STORE_FAST               0 (ethan_username)

269         130 LOAD_GLOBAL              5 (NULL + linex)
            140 CALL                     0
            148 POP_TOP

270         150 LOAD_GLOBAL              3 (NULL + print)
            160 LOAD_CONST               5 (' \x1b[1;32m[\x1b[1;31m1\x1b[1;32m] AUTO PASSWORD')
            162 CALL                     1
            170 POP_TOP

271         172 LOAD_GLOBAL              3 (NULL + print)
            182 LOAD_CONST               6 (' \x1b[1;32m[\x1b[1;31m2\x1b[1;32m] MANUAL PASSWORD')
            184 CALL                     1
            192 POP_TOP

272         194 LOAD_GLOBAL              5 (NULL + linex)
            204 CALL                     0
            212 POP_TOP

273         214 LOAD_GLOBAL              7 (NULL + input)
            224 LOAD_CONST               4 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] CHOOSE : ')
            226 CALL                     1
            234 STORE_FAST               1 (ethan_password)

274         236 LOAD_GLOBAL              5 (NULL + linex)
            246 CALL                     0
            254 POP_TOP

275         256 LOAD_FAST                1 (ethan_password)
            258 LOAD_CONST               7 (('2', '02'))
            260 CONTAINS_OP              0
            262 POP_JUMP_IF_FALSE       21 (to 306)

276         264 LOAD_GLOBAL              7 (NULL + input)
            274 LOAD_CONST               8 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] ENTER CUSTOM PASSWORD : ')
            276 CALL                     1
            284 STORE_FAST               2 (pasw2)

277         286 LOAD_GLOBAL              5 (NULL + linex)
            296 CALL                     0
            304 POP_TOP

278     >>  306 LOAD_GLOBAL              1 (NULL + clear)
            316 CALL                     0
            324 POP_TOP

279         326 LOAD_GLOBAL              3 (NULL + print)
            336 LOAD_CONST               9 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] TOTAL UID  \x1b[1;33m: \x1b[1;37m50000')
            338 CALL                     1
            346 POP_TOP

280         348 LOAD_GLOBAL              3 (NULL + print)
            358 LOAD_CONST              10 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] IF NO RESULT \x1b[1;33m[\x1b[1;31mON\x1b[1;33m/\x1b[1;31mOFF\x1b[1;33m] \x1b[1;32mAIRPLAN MODE')
            360 CALL                     1
            368 POP_TOP

281         370 LOAD_GLOBAL              5 (NULL + linex)
            380 CALL                     0
            388 POP_TOP

282         390 LOAD_GLOBAL              9 (NULL + range)
            400 LOAD_CONST              11 (50000)
            402 CALL                     1
            410 GET_ITER
        >>  412 EXTENDED_ARG             4
            414 FOR_ITER              1257 (to 2932)
            418 STORE_FAST               3 (make)

284         420 LOAD_GLOBAL             11 (NULL + random)
            430 LOAD_ATTR               12 (choice)
            450 LOAD_GLOBAL             14 (P)
            460 LOAD_GLOBAL             16 (M)
            470 LOAD_GLOBAL             18 (H)
            480 LOAD_GLOBAL             20 (K)
            490 LOAD_GLOBAL             22 (B)
            500 LOAD_GLOBAL             24 (U)
            510 LOAD_GLOBAL             26 (O)
            520 LOAD_GLOBAL             28 (N)
            530 BUILD_LIST               8
            532 CALL                     1
            540 STORE_FAST               4 (boos)

285         542 LOAD_GLOBAL             30 (sys)
            552 LOAD_ATTR               32 (stdout)
            572 LOAD_ATTR               35 (NULL|self + write)
            592 LOAD_CONST              12 ('\r\r\x1b[1;37m<[')
            594 LOAD_FAST                4 (boos)
            596 FORMAT_VALUE             0
            598 LOAD_CONST              13 ('SAMEER-XD\x1b[1;37m]<×>[')
            600 LOAD_FAST                3 (make)
            602 LOAD_CONST              14 (1)
            604 BINARY_OP                0 (+)
            608 FORMAT_VALUE             0
            610 LOAD_CONST              15 ('|\x1b[1;32m')
            612 LOAD_GLOBAL             36 (oks)
            622 FORMAT_VALUE             0
            624 LOAD_CONST              16 ('\x1b[1;37m]> ')
            626 BUILD_STRING             7
            628 CALL                     1
            636 POP_TOP
            638 LOAD_GLOBAL             30 (sys)
            648 LOAD_ATTR               32 (stdout)
            668 LOAD_ATTR               39 (NULL|self + flush)
            688 CALL                     0
            696 POP_TOP

287         698 LOAD_GLOBAL             41 (NULL + requests)
            708 LOAD_ATTR               42 (Session)
            728 CALL                     0
            736 STORE_FAST               5 (ses)

288         738 LOAD_FAST                5 (ses)
            740 LOAD_ATTR               45 (NULL|self + get)
            760 LOAD_CONST              17 ('https://x.facebook.com/reg')
            762 LOAD_CONST              18 ('1')
            764 LOAD_CONST              19 ('')
            766 LOAD_CONST              20 ('rdr_0t3qOXoIHbMS6isLw')
            768 LOAD_CONST              21 ('deprecated')
            770 LOAD_CONST              22 (('_rdc', '_rdr', 'wtsid', 'refsrc'))
            772 BUILD_CONST_KEY_MAP      4
            774 KW_NAMES                23 (('url', 'params'))
            776 CALL                     2
            784 STORE_FAST               6 (response)

289         786 LOAD_FAST                5 (ses)
            788 LOAD_ATTR               45 (NULL|self + get)
            808 LOAD_CONST              24 ('https://x.facebook.com')
            810 CALL                     1
            818 LOAD_ATTR               46 (text)
            838 STORE_FAST               7 (mts)

290         840 LOAD_GLOBAL             49 (NULL + re)
            850 LOAD_ATTR               50 (search)
            870 LOAD_CONST              25 ('name="m_ts" value="(.*?)"')
            872 LOAD_GLOBAL             53 (NULL + str)
            882 LOAD_FAST                7 (mts)
            884 CALL                     1
            892 CALL                     2
            900 LOAD_ATTR               55 (NULL|self + group)
            920 LOAD_CONST              14 (1)
            922 CALL                     1
            930 STORE_FAST               8 (m_ts)

291         932 LOAD_GLOBAL             57 (NULL + extractor)
            942 LOAD_FAST                6 (response)
            944 LOAD_ATTR               46 (text)
            964 CALL                     1
            972 STORE_FAST               9 (formula)

292         974 LOAD_FAST                0 (ethan_username)
            976 LOAD_CONST              26 (('1', '01'))
            978 CONTAINS_OP              0
            980 POP_JUMP_IF_FALSE       13 (to 1008)

293         982 LOAD_GLOBAL             59 (NULL + fake_philippines)
            992 CALL                     0
           1000 UNPACK_SEQUENCE          2
           1004 STORE_FAST              10 (firstname)
           1006 STORE_FAST              11 (lastname)

294     >> 1008 LOAD_FAST                0 (ethan_username)
           1010 LOAD_CONST               7 (('2', '02'))
           1012 CONTAINS_OP              0
           1014 POP_JUMP_IF_FALSE       13 (to 1042)

295        1016 LOAD_GLOBAL             61 (NULL + fake_indonesia)
           1026 CALL                     0
           1034 UNPACK_SEQUENCE          2
           1038 STORE_FAST              10 (firstname)
           1040 STORE_FAST              11 (lastname)

296     >> 1042 LOAD_FAST                0 (ethan_username)
           1044 LOAD_CONST              27 (('3', '03'))
           1046 CONTAINS_OP              0
           1048 POP_JUMP_IF_FALSE       13 (to 1076)

297        1050 LOAD_GLOBAL             63 (NULL + fake_vietnamese)
           1060 CALL                     0
           1068 UNPACK_SEQUENCE          2
           1072 STORE_FAST              10 (firstname)
           1074 STORE_FAST              11 (lastname)

298     >> 1076 LOAD_GLOBAL             11 (NULL + random)
           1086 LOAD_ATTR               12 (choice)
           1106 BUILD_LIST               0
           1108 LOAD_CONST              28 (('gmail.com', 'hotmail.com', 'outlook.com', 'yahoo.com', 'myyahoo.com', 'protonmail.com', 'live.com', 'rocket.com'))
           1110 LIST_EXTEND              1
           1112 CALL                     1
           1120 STORE_FAST              12 (domain)

299        1122 LOAD_FAST_CHECK         10 (firstname)
           1124 LOAD_ATTR               65 (NULL|self + lower)
           1144 CALL                     0
           1152 FORMAT_VALUE             0
           1154 LOAD_FAST_CHECK         11 (lastname)
           1156 LOAD_ATTR               65 (NULL|self + lower)
           1176 CALL                     0
           1184 FORMAT_VALUE             0
           1186 LOAD_GLOBAL             11 (NULL + random)
           1196 LOAD_ATTR               66 (randint)
           1216 LOAD_CONST              29 (10)
           1218 LOAD_CONST              30 (99)
           1220 CALL                     2
           1228 FORMAT_VALUE             0
           1230 LOAD_CONST              31 ('@')
           1232 LOAD_FAST               12 (domain)
           1234 FORMAT_VALUE             0
           1236 BUILD_STRING             5
           1238 STORE_FAST              13 (email2)

300        1240 LOAD_FAST                1 (ethan_password)
           1242 LOAD_CONST              26 (('1', '01'))
           1244 CONTAINS_OP              0
           1246 POP_JUMP_IF_FALSE       34 (to 1316)

301        1248 LOAD_FAST               10 (firstname)
           1250 LOAD_ATTR               65 (NULL|self + lower)
           1270 CALL                     0
           1278 FORMAT_VALUE             0
           1280 LOAD_FAST               11 (lastname)
           1282 LOAD_ATTR               65 (NULL|self + lower)
           1302 CALL                     0
           1310 FORMAT_VALUE             0
           1312 BUILD_STRING             2
           1314 STORE_FAST               2 (pasw2)

304     >> 1316 LOAD_CONST               0 (None)
           1318 STORE_FAST              14 (cookies)

305        1320 LOAD_CONST               0 (None)
           1322 STORE_FAST              15 (payload1)

306        1324 BUILD_MAP                0
           1326 STORE_FAST              16 (payload2)

307        1328 BUILD_MAP                0
           1330 STORE_FAST              17 (payload3)

308        1332 BUILD_MAP                0

309        1334 LOAD_CONST              32 ('ccp')
           1336 LOAD_CONST              33 ('2')

308        1338 MAP_ADD                  1

310        1340 LOAD_CONST              34 ('reg_instance')
           1342 LOAD_GLOBAL             53 (NULL + str)
           1352 LOAD_FAST                9 (formula)
           1354 LOAD_CONST              34 ('reg_instance')
           1356 BINARY_SUBSCR
           1360 CALL                     1

308        1368 MAP_ADD                  1

311        1370 LOAD_CONST              35 ('submission_request')
           1372 LOAD_CONST              36 ('true')

308        1374 MAP_ADD                  1

312        1376 LOAD_CONST              37 ('helper')
           1378 LOAD_CONST              19 ('')

308        1380 MAP_ADD                  1

313        1382 LOAD_CONST              38 ('reg_impression_id')
           1384 LOAD_GLOBAL             53 (NULL + str)
           1394 LOAD_FAST                9 (formula)
           1396 LOAD_CONST              38 ('reg_impression_id')
           1398 BINARY_SUBSCR
           1402 CALL                     1

308        1410 MAP_ADD                  1

314        1412 LOAD_CONST              39 ('ns')
           1414 LOAD_CONST              18 ('1')

308        1416 MAP_ADD                  1

315        1418 LOAD_CONST              40 ('zero_header_af_client')
           1420 LOAD_CONST              19 ('')

308        1422 MAP_ADD                  1

316        1424 LOAD_CONST              41 ('app_id')
           1426 LOAD_CONST              42 ('103')

308        1428 MAP_ADD                  1

317        1430 LOAD_CONST              43 ('logger_id')
           1432 LOAD_GLOBAL             53 (NULL + str)
           1442 LOAD_FAST                9 (formula)
           1444 LOAD_CONST              43 ('logger_id')
           1446 BINARY_SUBSCR
           1450 CALL                     1

308        1458 MAP_ADD                  1

318        1460 LOAD_CONST              44 ('field_names[0]')
           1462 LOAD_CONST              45 ('firstname')

308        1464 MAP_ADD                  1

319        1466 LOAD_CONST              45 ('firstname')
           1468 LOAD_FAST               10 (firstname)

308        1470 MAP_ADD                  1

320        1472 LOAD_CONST              46 ('lastname')
           1474 LOAD_FAST               11 (lastname)

308        1476 MAP_ADD                  1

321        1478 LOAD_CONST              47 ('field_names[1]')
           1480 LOAD_CONST              48 ('birthday_wrapper')

308        1482 MAP_ADD                  1

322        1484 LOAD_CONST              49 ('birthday_day')
           1486 LOAD_GLOBAL             53 (NULL + str)
           1496 LOAD_GLOBAL             11 (NULL + random)
           1506 LOAD_ATTR               66 (randint)
           1526 LOAD_CONST              14 (1)
           1528 LOAD_CONST              50 (28)
           1530 CALL                     2
           1538 CALL                     1

308        1546 MAP_ADD                  1

323        1548 LOAD_CONST              51 ('birthday_month')
           1550 LOAD_GLOBAL             53 (NULL + str)
           1560 LOAD_GLOBAL             11 (NULL + random)
           1570 LOAD_ATTR               66 (randint)
           1590 LOAD_CONST              14 (1)
           1592 LOAD_CONST              52 (12)
           1594 CALL                     2
           1602 CALL                     1

308        1610 MAP_ADD                  1

324        1612 LOAD_CONST              53 ('birthday_year')
           1614 LOAD_GLOBAL             53 (NULL + str)
           1624 LOAD_GLOBAL             11 (NULL + random)
           1634 LOAD_ATTR               66 (randint)
           1654 LOAD_CONST              54 (1992)
           1656 LOAD_CONST              55 (2009)
           1658 CALL                     2
           1666 CALL                     1

308        1674 MAP_ADD                  1

325        1676 LOAD_CONST              56 ('age_step_input')
           1678 LOAD_CONST              19 ('')

308        1680 MAP_ADD                  1
           1682 BUILD_MAP                0

326        1684 LOAD_CONST              57 ('did_use_age')
           1686 LOAD_CONST              58 ('false')

308        1688 MAP_ADD                  1

327        1690 LOAD_CONST              59 ('field_names[2]')
           1692 LOAD_CONST              60 ('reg_email__')

308        1694 MAP_ADD                  1

328        1696 LOAD_CONST              60 ('reg_email__')
           1698 LOAD_FAST               13 (email2)

308        1700 MAP_ADD                  1

329        1702 LOAD_CONST              61 ('field_names[3]')
           1704 LOAD_CONST              62 ('sex')

308        1706 MAP_ADD                  1

330        1708 LOAD_CONST              62 ('sex')
           1710 LOAD_CONST              33 ('2')

308        1712 MAP_ADD                  1

331        1714 LOAD_CONST              63 ('preferred_pronoun')
           1716 LOAD_CONST              19 ('')

308        1718 MAP_ADD                  1

332        1720 LOAD_CONST              64 ('custom_gender')
           1722 LOAD_CONST              19 ('')

308        1724 MAP_ADD                  1

333        1726 LOAD_CONST              65 ('field_names[4]')
           1728 LOAD_CONST              66 ('reg_passwd__')

308        1730 MAP_ADD                  1

334        1732 LOAD_CONST              67 ('name_suggest_elig')
           1734 LOAD_CONST              58 ('false')

308        1736 MAP_ADD                  1

335        1738 LOAD_CONST              68 ('was_shown_name_suggestions')
           1740 LOAD_CONST              58 ('false')

308        1742 MAP_ADD                  1

336        1744 LOAD_CONST              69 ('did_use_suggested_name')
           1746 LOAD_CONST              58 ('false')

308        1748 MAP_ADD                  1

337        1750 LOAD_CONST              70 ('use_custom_gender')
           1752 LOAD_CONST              58 ('false')

308        1754 MAP_ADD                  1

338        1756 LOAD_CONST              71 ('guid')
           1758 LOAD_CONST              19 ('')

308        1760 MAP_ADD                  1

339        1762 LOAD_CONST              72 ('pre_form_step')
           1764 LOAD_CONST              19 ('')

308        1766 MAP_ADD                  1

340        1768 LOAD_CONST              73 ('encpass')
           1770 LOAD_CONST              74 ('#PWD_BROWSER:0:{}:{}')
           1772 LOAD_ATTR               69 (NULL|self + format)
           1792 LOAD_GLOBAL             53 (NULL + str)
           1802 LOAD_GLOBAL             71 (NULL + time)
           1812 LOAD_ATTR               70 (time)
           1832 CALL                     0
           1840 CALL                     1
           1848 LOAD_ATTR               73 (NULL|self + split)
           1868 LOAD_CONST              75 ('.')
           1870 CALL                     1
           1878 LOAD_CONST              76 (0)
           1880 BINARY_SUBSCR
           1884 LOAD_FAST_CHECK          2 (pasw2)
           1886 CALL                     2

308        1894 MAP_ADD                  1

341        1896 LOAD_CONST              77 ('submit')
           1898 LOAD_CONST              78 ('Sign Up')

308        1900 MAP_ADD                  1

342        1902 LOAD_CONST              79 ('fb_dtsg')
           1904 LOAD_CONST              80 ('NAcMC2x5X2VrJ7jhipS0eIpYv1zLRrDsb5y2wzau2bw3ipw88fbS_9A:0:0')

308        1906 MAP_ADD                  1
           1908 DICT_UPDATE              1

343        1910 LOAD_GLOBAL             53 (NULL + str)
           1920 LOAD_FAST                9 (formula)
           1922 LOAD_CONST              81 ('jazoest')
           1924 BINARY_SUBSCR
           1928 CALL                     1

344        1936 LOAD_GLOBAL             53 (NULL + str)
           1946 LOAD_FAST                9 (formula)
           1948 LOAD_CONST              82 ('lsd')
           1950 BINARY_SUBSCR
           1954 CALL                     1

345        1962 LOAD_CONST              83 ('1ZaaAG1mxu1oz-l0BBBzEnxG6U4a2i5U4e0C8dEc8uwcC4o2fwcW4o3Bw4Ewk9E4W0pKq0FE6S0x81vohw5Owk8aE36wqEd8dE2YwbK0iC1qw8W0k-0jG3qaw4kwbS1Lw9C0le0ue0QU')

346        1964 LOAD_CONST              19 ('')

347        1966 LOAD_CONST              84 ('p')

348        1968 LOAD_CONST              18 ('1')

349        1970 LOAD_CONST              85 ('AYkiA9jnQluJEy73F8jWiQ3NTzmH7L6RFbnJ_SMT_duZcpo2yLDpuVXfU2doLhZ-H1lSX6ucxsegViw9lLO6uRx31-SpnBlUEDawD_8U7AY4kQ')

350        1972 LOAD_CONST              86 ('0')

308        1974 LOAD_CONST              87 (('jazoest', 'lsd', '__dyn', '__csr', '__req', '__fmt', '__a', '__user'))
           1976 BUILD_CONST_KEY_MAP      8
           1978 DICT_UPDATE              1
           1980 STORE_FAST              17 (payload3)

352        1982 BUILD_MAP                0

353        1984 LOAD_CONST              88 ('Host')
           1986 LOAD_CONST              89 ('m.facebook.com')

352        1988 MAP_ADD                  1

354        1990 LOAD_CONST              90 ('Connection')
           1992 LOAD_CONST              91 ('keep-alive')

352        1994 MAP_ADD                  1

355        1996 LOAD_CONST              92 ('Upgrade-Insecure-Requests')
           1998 LOAD_CONST              18 ('1')

352        2000 MAP_ADD                  1

356        2002 LOAD_CONST              93 ('User-Agent')
           2004 LOAD_GLOBAL             75 (NULL + W_ueragent)
           2014 CALL                     0

352        2022 MAP_ADD                  1

357        2024 LOAD_CONST              94 ('Accept')
           2026 LOAD_CONST              95 ('text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7')

352        2028 MAP_ADD                  1

358        2030 LOAD_CONST              96 ('dnt')
           2032 LOAD_CONST              18 ('1')

352        2034 MAP_ADD                  1

359        2036 LOAD_CONST              97 ('X-Requested-With')
           2038 LOAD_CONST              98 ('mark.via.gp')

352        2040 MAP_ADD                  1

360        2042 LOAD_CONST              99 ('Sec-Fetch-Site')
           2044 LOAD_CONST             100 ('none')

352        2046 MAP_ADD                  1

361        2048 LOAD_CONST             101 ('Sec-Fetch-Mode')
           2050 LOAD_CONST             102 ('navigate')

352        2052 MAP_ADD                  1

362        2054 LOAD_CONST             103 ('Sec-Fetch-User')
           2056 LOAD_CONST             104 ('?1')

352        2058 MAP_ADD                  1

363        2060 LOAD_CONST             105 ('Sec-Fetch-Dest')
           2062 LOAD_CONST             106 ('document')

352        2064 MAP_ADD                  1

364        2066 LOAD_CONST             107 ('dpr')
           2068 LOAD_CONST             108 ('1.75')

352        2070 MAP_ADD                  1

365        2072 LOAD_CONST             109 ('viewport-width')
           2074 LOAD_CONST             110 ('980')

352        2076 MAP_ADD                  1

366        2078 LOAD_CONST             111 ('sec-ch-ua')
           2080 LOAD_CONST             112 ('"Android WebView";v="131", "Chromium";v="131", "Not_A Brand";v="24"')

352        2082 MAP_ADD                  1

367        2084 LOAD_CONST             113 ('sec-ch-ua-mobile')
           2086 LOAD_CONST             104 ('?1')

352        2088 MAP_ADD                  1

368        2090 LOAD_CONST             114 ('sec-ch-ua-platform')
           2092 LOAD_CONST             115 ('"Android"')

352        2094 MAP_ADD                  1

369        2096 LOAD_CONST             116 ('sec-ch-ua-platform-version')
           2098 LOAD_CONST             117 ('""')

352        2100 MAP_ADD                  1

370        2102 LOAD_CONST             117 ('""')

371        2104 LOAD_CONST              19 ('')

372        2106 LOAD_CONST             118 ('dark')

373        2108 LOAD_CONST             119 ('gzip, deflate, br, zstd')

374        2110 LOAD_CONST             120 ('en-GB,en-US;q=0.9,en;q=0.8')

352        2112 LOAD_CONST             121 (('sec-ch-ua-model', 'sec-ch-ua-full-version-list', 'sec-ch-prefers-color-scheme', 'Accept-Encoding', 'Accept-Language'))
           2114 BUILD_CONST_KEY_MAP      5
           2116 DICT_UPDATE              1
           2118 STORE_FAST              18 (header1)

376        2120 LOAD_CONST             122 ('https://www.facebook.com/reg/submit/?privacy_mutation_token=eyJ0eXBlIjowLCJjcmVhdGlvbl90aW1lIjoxNzM0NDE0OTk2LCJjYWxsc2l0ZV9pZCI6OTA3OTI0NDAyOTQ4MDU4fQ%3D%3D&multi_step_form=1&skip_suma=0&shouldForceMTouch=1')
           2122 STORE_FAST              19 (reg_url)

377        2124 LOAD_FAST                5 (ses)
           2126 LOAD_ATTR               77 (NULL|self + post)
           2146 LOAD_FAST               19 (reg_url)
           2148 LOAD_FAST               17 (payload3)
           2150 LOAD_FAST               18 (header1)
           2152 LOAD_GLOBAL             78 (proxies)
           2162 KW_NAMES               123 (('data', 'headers', 'proxies'))
           2164 CALL                     4
           2172 STORE_FAST              20 (py_submit)

378        2174 LOAD_CONST             124 ('c_user')
           2176 LOAD_FAST               20 (py_submit)
           2178 LOAD_ATTR               80 (cookies)
           2198 CONTAINS_OP              0
           2200 EXTENDED_ARG             1
           2202 POP_JUMP_IF_FALSE      353 (to 2910)

382        2204 LOAD_CONST             125 (';')
           2206 LOAD_ATTR               83 (NULL|self + join)
           2226 LOAD_FAST                5 (ses)
           2228 LOAD_ATTR               80 (cookies)
           2248 LOAD_ATTR               85 (NULL|self + get_dict)
           2268 CALL                     0
           2276 LOAD_ATTR               87 (NULL|self + items)
           2296 CALL                     0
           2304 GET_ITER
           2306 LOAD_FAST_AND_CLEAR     21 (k)
           2308 LOAD_FAST_AND_CLEAR     22 (v)
           2310 SWAP                     3
           2312 BUILD_LIST               0
           2314 SWAP                     2
        >> 2316 FOR_ITER                13 (to 2346)
           2320 UNPACK_SEQUENCE          2
           2324 STORE_FAST              21 (k)
           2326 STORE_FAST              22 (v)
           2328 LOAD_FAST               21 (k)
           2330 LOAD_CONST             126 ('=')
           2332 BINARY_OP                0 (+)
           2336 LOAD_FAST               22 (v)
           2338 BINARY_OP                0 (+)
           2342 LIST_APPEND              2
           2344 JUMP_BACKWARD           15 (to 2316)
        >> 2346 END_FOR
           2348 SWAP                     3
           2350 STORE_FAST              22 (v)
           2352 STORE_FAST              21 (k)
           2354 CALL                     1
           2362 STORE_FAST              23 (cok)

383        2364 LOAD_GLOBAL             49 (NULL + re)
           2374 LOAD_ATTR               88 (findall)
           2394 LOAD_CONST             127 ('c_user=(.*?);')
           2396 LOAD_FAST               23 (cok)
           2398 CALL                     2
           2406 LOAD_CONST              76 (0)
           2408 BINARY_SUBSCR
           2412 STORE_FAST              24 (uid)

384        2414 LOAD_GLOBAL             91 (NULL + cvt)
           2424 LOAD_CONST             128 ('oks')
           2426 LOAD_FAST                5 (ses)
           2428 LOAD_ATTR               80 (cookies)
           2448 LOAD_ATTR               85 (NULL|self + get_dict)
           2468 CALL                     0
           2476 CALL                     2
           2484 LOAD_CONST             129 ('dpr=2;locale=en_US;wd=950x1835;m_page_voice=')
           2486 BINARY_OP                0 (+)
           2490 LOAD_FAST               24 (uid)
           2492 BINARY_OP                0 (+)
           2496 STORE_FAST              25 (coki)

385        2498 LOAD_GLOBAL              3 (NULL + print)
           2508 LOAD_CONST             130 ('\r\x1b[1;32m<[SAMEER-OK]> ')
           2510 LOAD_FAST               24 (uid)
           2512 BINARY_OP                0 (+)
           2516 LOAD_CONST             131 (' | ')
           2518 BINARY_OP                0 (+)
           2522 LOAD_FAST                2 (pasw2)
           2524 BINARY_OP                0 (+)
           2528 LOAD_CONST             132 ('\x1b[1;37m')
           2530 BINARY_OP                0 (+)
           2534 CALL                     1
           2542 POP_TOP

391        2544 LOAD_GLOBAL             92 (os)
           2554 LOAD_ATTR               94 (path)
           2574 LOAD_ATTR               83 (NULL|self + join)
           2594 LOAD_GLOBAL             96 (folder_path)
           2604 LOAD_CONST             133 ('SAMEER-OK.txt')
           2606 CALL                     2
           2614 STORE_FAST              26 (file_path_ok)

392        2616 LOAD_GLOBAL             92 (os)
           2626 LOAD_ATTR               94 (path)
           2646 LOAD_ATTR               83 (NULL|self + join)
           2666 LOAD_GLOBAL             96 (folder_path)
           2676 LOAD_CONST             134 ('SAMEER-COOKIE.txt')
           2678 CALL                     2
           2686 STORE_FAST              27 (file_path_cookies)

393        2688 LOAD_GLOBAL             99 (NULL + open)
           2698 LOAD_FAST               26 (file_path_ok)
           2700 LOAD_CONST             135 ('a')
           2702 CALL                     2
           2710 BEFORE_WITH
           2712 STORE_FAST              28 (file_ok)
           2714 LOAD_GLOBAL             99 (NULL + open)
           2724 LOAD_FAST               27 (file_path_cookies)
           2726 LOAD_CONST             135 ('a')
           2728 CALL                     2
           2736 BEFORE_WITH
           2738 STORE_FAST              29 (file_cookies)

394        2740 LOAD_FAST               28 (file_ok)
           2742 LOAD_ATTR               35 (NULL|self + write)
           2762 LOAD_FAST               24 (uid)
           2764 LOAD_CONST             131 (' | ')
           2766 BINARY_OP                0 (+)
           2770 LOAD_FAST                2 (pasw2)
           2772 BINARY_OP                0 (+)
           2776 LOAD_CONST             136 ('\n')
           2778 BINARY_OP                0 (+)
           2782 CALL                     1
           2790 POP_TOP

395        2792 LOAD_FAST               29 (file_cookies)
           2794 LOAD_ATTR               35 (NULL|self + write)
           2814 LOAD_FAST               24 (uid)
           2816 LOAD_CONST             131 (' | ')
           2818 BINARY_OP                0 (+)
           2822 LOAD_FAST                2 (pasw2)
           2824 BINARY_OP                0 (+)
           2828 LOAD_CONST             137 (' |-----> ')
           2830 BINARY_OP                0 (+)
           2834 LOAD_FAST               25 (coki)
           2836 BINARY_OP                0 (+)
           2840 LOAD_CONST             136 ('\n')
           2842 BINARY_OP                0 (+)
           2846 CALL                     1
           2854 POP_TOP

393        2856 LOAD_CONST               0 (None)
           2858 LOAD_CONST               0 (None)
           2860 LOAD_CONST               0 (None)
           2862 CALL                     2
           2870 POP_TOP
        >> 2872 LOAD_CONST               0 (None)
           2874 LOAD_CONST               0 (None)
           2876 LOAD_CONST               0 (None)
           2878 CALL                     2
           2886 POP_TOP

396     >> 2888 LOAD_GLOBAL             36 (oks)
           2898 LOAD_CONST              14 (1)
           2900 BINARY_OP               13 (+=)
           2904 STORE_GLOBAL            18 (oks)
           2906 EXTENDED_ARG             4
           2908 JUMP_BACKWARD         1249 (to 412)

400     >> 2910 LOAD_GLOBAL            100 (cps)
           2920 LOAD_CONST              14 (1)
           2922 BINARY_OP               13 (+=)
           2926 STORE_GLOBAL            50 (cps)
           2928 EXTENDED_ARG             4
           2930 JUMP_BACKWARD         1260 (to 412)

282     >> 2932 END_FOR
           2934 RETURN_CONST             0 (None)
        >> 2936 SWAP                     2
           2938 POP_TOP

382        2940 SWAP                     3
           2942 STORE_FAST              22 (v)
           2944 STORE_FAST              21 (k)
           2946 RERAISE                  0

393     >> 2948 PUSH_EXC_INFO
           2950 WITH_EXCEPT_START
           2952 POP_JUMP_IF_TRUE         1 (to 2956)
           2954 RERAISE                  2
        >> 2956 POP_TOP
           2958 POP_EXCEPT
           2960 POP_TOP
           2962 POP_TOP
           2964 JUMP_BACKWARD           47 (to 2872)
        >> 2966 COPY                     3
           2968 POP_EXCEPT
           2970 RERAISE                  1
        >> 2972 PUSH_EXC_INFO
           2974 WITH_EXCEPT_START
           2976 POP_JUMP_IF_TRUE         1 (to 2980)
           2978 RERAISE                  2
        >> 2980 POP_TOP
           2982 POP_EXCEPT
           2984 POP_TOP
           2986 POP_TOP
           2988 JUMP_BACKWARD           51 (to 2888)
        >> 2990 COPY                     3
           2992 POP_EXCEPT
           2994 RERAISE                  1
ExceptionTable:
  2312 to 2346 -> 2936 [6]
  2712 to 2736 -> 2972 [2] lasti
  2738 to 2854 -> 2948 [3] lasti
  2856 to 2870 -> 2972 [2] lasti
  2948 to 2956 -> 2966 [5] lasti
  2958 to 2970 -> 2972 [2] lasti
  2972 to 2980 -> 2990 [4] lasti

Disassembly of <code object auto_create_fb_method_2_ at 0x5558ae286820, file " ", line 402>:
402           0 RESUME                   0

403           2 LOAD_GLOBAL              1 (NULL + clear)
             12 CALL                     0
             20 POP_TOP

404          22 LOAD_GLOBAL              3 (NULL + print)
             32 LOAD_CONST               1 (' \x1b[1;32m[\x1b[1;31m1\x1b[1;32m] NAME PHILIPPINE')
             34 CALL                     1
             42 POP_TOP

405          44 LOAD_GLOBAL              3 (NULL + print)
             54 LOAD_CONST               2 (' \x1b[1;32m[\x1b[1;31m2\x1b[1;32m] NAME INDONESIA')
             56 CALL                     1
             64 POP_TOP

406          66 LOAD_GLOBAL              3 (NULL + print)
             76 LOAD_CONST               3 (' \x1b[1;32m[\x1b[1;31m3\x1b[1;32m] NAME VIETNAMESE')
             78 CALL                     1
             86 POP_TOP

407          88 LOAD_GLOBAL              5 (NULL + linex)
             98 CALL                     0
            106 POP_TOP

408         108 LOAD_GLOBAL              7 (NULL + input)
            118 LOAD_CONST               4 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] CHOOSE : ')
            120 CALL                     1
            128 STORE_FAST               0 (ethan_username)

409         130 LOAD_GLOBAL              5 (NULL + linex)
            140 CALL                     0
            148 POP_TOP

410         150 LOAD_GLOBAL              3 (NULL + print)
            160 LOAD_CONST               5 (' \x1b[1;32m[\x1b[1;31m1\x1b[1;32m] AUTO PASSWORD')
            162 CALL                     1
            170 POP_TOP

411         172 LOAD_GLOBAL              3 (NULL + print)
            182 LOAD_CONST               6 (' \x1b[1;32m[\x1b[1;31m2\x1b[1;32m] MANUAL PASSWORD')
            184 CALL                     1
            192 POP_TOP

412         194 LOAD_GLOBAL              5 (NULL + linex)
            204 CALL                     0
            212 POP_TOP

413         214 LOAD_GLOBAL              7 (NULL + input)
            224 LOAD_CONST               4 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] CHOOSE : ')
            226 CALL                     1
            234 STORE_FAST               1 (ethan_password)

414         236 LOAD_GLOBAL              5 (NULL + linex)
            246 CALL                     0
            254 POP_TOP

415         256 LOAD_FAST                1 (ethan_password)
            258 LOAD_CONST               7 (('2', '02'))
            260 CONTAINS_OP              0
            262 POP_JUMP_IF_FALSE       21 (to 306)

416         264 LOAD_GLOBAL              7 (NULL + input)
            274 LOAD_CONST               8 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] ENTER CUSTOM PASSWORD : ')
            276 CALL                     1
            284 STORE_FAST               2 (pasw2)

417         286 LOAD_GLOBAL              5 (NULL + linex)
            296 CALL                     0
            304 POP_TOP

418     >>  306 LOAD_GLOBAL              9 (NULL + range)
            316 LOAD_CONST               9 (1000)
            318 CALL                     1
            326 GET_ITER
        >>  328 EXTENDED_ARG             3
            330 FOR_ITER               808 (to 1950)
            334 STORE_FAST               3 (make)

419         336 LOAD_GLOBAL             10 (sys)
            346 LOAD_ATTR               12 (stdout)
            366 LOAD_ATTR               15 (NULL|self + write)
            386 LOAD_CONST              10 ('\r\r\x1b[1;37m<[')
            388 LOAD_GLOBAL             16 (boos)
            398 FORMAT_VALUE             0
            400 LOAD_CONST              11 ('SAMEER-XD\x1b[1;37m]<×>[')
            402 LOAD_FAST                3 (make)
            404 LOAD_CONST              12 (1)
            406 BINARY_OP                0 (+)
            410 FORMAT_VALUE             0
            412 LOAD_CONST              13 ('|\x1b[1;32m')
            414 LOAD_GLOBAL             19 (NULL + len)
            424 LOAD_GLOBAL             20 (ok)
            434 CALL                     1
            442 FORMAT_VALUE             0
            444 LOAD_CONST              14 ('\x1b[1;37m]> ')
            446 BUILD_STRING             7
            448 CALL                     1
            456 POP_TOP
            458 LOAD_GLOBAL             10 (sys)
            468 LOAD_ATTR               12 (stdout)
            488 LOAD_ATTR               23 (NULL|self + flush)
            508 CALL                     0
            516 POP_TOP

420         518 LOAD_GLOBAL             25 (NULL + requests)
            528 LOAD_ATTR               26 (Session)
            548 CALL                     0
            556 STORE_FAST               4 (ses)

421         558 LOAD_GLOBAL             29 (NULL + Faker)
            568 CALL                     0
            576 STORE_FAST               5 (fake)

422         578 LOAD_CONST              15 ('882a8490361da98702bf97a021ddc14d')
            580 STORE_FAST               6 (api_key)

423         582 LOAD_CONST              16 ('62f8ce9f74b12f84c123cc23437a4a32')
            584 STORE_FAST               7 (secret)

424         586 LOAD_GLOBAL             31 (NULL + random)
            596 LOAD_ATTR               32 (choice)
            616 LOAD_CONST              17 ('M')
            618 LOAD_CONST              18 ('F')
            620 BUILD_LIST               2
            622 CALL                     1
            630 STORE_FAST               8 (gender)

425         632 LOAD_FAST                0 (ethan_username)
            634 LOAD_CONST              19 (('1', '01'))
            636 CONTAINS_OP              0
            638 POP_JUMP_IF_FALSE       13 (to 666)

426         640 LOAD_GLOBAL             35 (NULL + fake_philippines)
            650 CALL                     0
            658 UNPACK_SEQUENCE          2
            662 STORE_FAST               9 (firstname)
            664 STORE_FAST              10 (lastname)

427     >>  666 LOAD_FAST                0 (ethan_username)
            668 LOAD_CONST               7 (('2', '02'))
            670 CONTAINS_OP              0
            672 POP_JUMP_IF_FALSE       13 (to 700)

428         674 LOAD_GLOBAL             37 (NULL + fake_indonesia)
            684 CALL                     0
            692 UNPACK_SEQUENCE          2
            696 STORE_FAST               9 (firstname)
            698 STORE_FAST              10 (lastname)

429     >>  700 LOAD_FAST                0 (ethan_username)
            702 LOAD_CONST              20 (('3', '03'))
            704 CONTAINS_OP              0
            706 POP_JUMP_IF_FALSE       13 (to 734)

430         708 LOAD_GLOBAL             39 (NULL + fake_vietnamese)
            718 CALL                     0
            726 UNPACK_SEQUENCE          2
            730 STORE_FAST               9 (firstname)
            732 STORE_FAST              10 (lastname)

431     >>  734 LOAD_GLOBAL             31 (NULL + random)
            744 LOAD_ATTR               32 (choice)
            764 BUILD_LIST               0
            766 LOAD_CONST              21 (('gmail.com', 'hotmail.com', 'outlook.com', 'yahoo.com', 'myyahoo.com', 'protonmail.com', 'live.com', 'rocket.com'))
            768 LIST_EXTEND              1
            770 CALL                     1
            778 STORE_FAST              11 (domain)

432         780 LOAD_FAST_CHECK          9 (firstname)
            782 LOAD_ATTR               41 (NULL|self + lower)
            802 CALL                     0
            810 FORMAT_VALUE             0
            812 LOAD_FAST_CHECK         10 (lastname)
            814 LOAD_ATTR               41 (NULL|self + lower)
            834 CALL                     0
            842 FORMAT_VALUE             0
            844 LOAD_GLOBAL             31 (NULL + random)
            854 LOAD_ATTR               42 (randint)
            874 LOAD_CONST              22 (10)
            876 LOAD_CONST              23 (99)
            878 CALL                     2
            886 FORMAT_VALUE             0
            888 LOAD_CONST              24 ('@')
            890 LOAD_FAST               11 (domain)
            892 FORMAT_VALUE             0
            894 BUILD_STRING             5
            896 STORE_FAST              12 (email2)

433         898 LOAD_FAST                1 (ethan_password)
            900 LOAD_CONST              19 (('1', '01'))
            902 CONTAINS_OP              0
            904 POP_JUMP_IF_FALSE       34 (to 974)

434         906 LOAD_FAST                9 (firstname)
            908 LOAD_ATTR               41 (NULL|self + lower)
            928 CALL                     0
            936 FORMAT_VALUE             0
            938 LOAD_FAST               10 (lastname)
            940 LOAD_ATTR               41 (NULL|self + lower)
            960 CALL                     0
            968 FORMAT_VALUE             0
            970 BUILD_STRING             2
            972 STORE_FAST               2 (pasw2)

435     >>  974 LOAD_GLOBAL             45 (NULL + time)
            984 LOAD_ATTR               46 (sleep)
           1004 LOAD_CONST              25 (5)
           1006 CALL                     1
           1014 POP_TOP

436        1016 LOAD_GLOBAL              3 (NULL + print)
           1026 LOAD_CONST              26 ('\r \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] NAME   : ')
           1028 LOAD_FAST                9 (firstname)
           1030 FORMAT_VALUE             0
           1032 LOAD_CONST              27 (' ')
           1034 LOAD_FAST               10 (lastname)
           1036 FORMAT_VALUE             0
           1038 BUILD_STRING             4
           1040 CALL                     1
           1048 POP_TOP

437        1050 LOAD_GLOBAL              3 (NULL + print)
           1060 LOAD_CONST              28 ('\r \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] EMAIL  : ')
           1062 LOAD_FAST               12 (email2)
           1064 FORMAT_VALUE             0
           1066 BUILD_STRING             2
           1068 CALL                     1
           1076 POP_TOP

438        1078 LOAD_FAST                5 (fake)
           1080 LOAD_ATTR               49 (NULL|self + date_of_birth)
           1100 LOAD_CONST              29 (18)
           1102 LOAD_CONST              30 (90)
           1104 KW_NAMES                31 (('minimum_age', 'maximum_age'))
           1106 CALL                     2
           1114 STORE_FAST              13 (birthday)

439        1116 BUILD_MAP                0

440        1118 LOAD_CONST              32 ('api_key')
           1120 LOAD_FAST                6 (api_key)

439        1122 MAP_ADD                  1

441        1124 LOAD_CONST              33 ('attempt_login')
           1126 LOAD_CONST              34 (True)

439        1128 MAP_ADD                  1

442        1130 LOAD_CONST              35 ('birthday')
           1132 LOAD_FAST               13 (birthday)
           1134 LOAD_ATTR               51 (NULL|self + strftime)
           1154 LOAD_CONST              36 ('%Y-%m-%d')
           1156 CALL                     1

439        1164 MAP_ADD                  1

443        1166 LOAD_CONST              37 ('client_country_code')
           1168 LOAD_CONST              38 ('US')

439        1170 MAP_ADD                  1

444        1172 LOAD_CONST              39 ('fb_api_caller_class')
           1174 LOAD_CONST              40 ('com.facebook.registration.protocol.RegisterAccountMethod')

439        1176 MAP_ADD                  1

445        1178 LOAD_CONST              41 ('fb_api_req_friendly_name')
           1180 LOAD_CONST              42 ('registerAccount')

439        1182 MAP_ADD                  1

446        1184 LOAD_CONST              43 ('firstname')
           1186 LOAD_FAST                9 (firstname)

439        1188 MAP_ADD                  1

447        1190 LOAD_CONST              44 ('format')
           1192 LOAD_CONST              45 ('json')

439        1194 MAP_ADD                  1

448        1196 LOAD_CONST              46 ('gender')
           1198 LOAD_FAST                8 (gender)

439        1200 MAP_ADD                  1

449        1202 LOAD_CONST              47 ('lastname')
           1204 LOAD_FAST               10 (lastname)

439        1206 MAP_ADD                  1

450        1208 LOAD_CONST              48 ('email')
           1210 LOAD_FAST               12 (email2)

439        1212 MAP_ADD                  1

451        1214 LOAD_CONST              49 ('locale')
           1216 LOAD_CONST              50 ('en_US')

439        1218 MAP_ADD                  1

452        1220 LOAD_CONST              51 ('method')
           1222 LOAD_CONST              52 ('user.register')

439        1224 MAP_ADD                  1

453        1226 LOAD_CONST              53 ('password')
           1228 LOAD_FAST_CHECK          2 (pasw2)

439        1230 MAP_ADD                  1

454        1232 LOAD_CONST              54 ('reg_instance')
           1234 LOAD_GLOBAL             53 (NULL + generate_random_string)
           1244 LOAD_CONST              55 (32)
           1246 CALL                     1

439        1254 MAP_ADD                  1

455        1256 LOAD_CONST              56 ('return_multiple_errors')
           1258 LOAD_CONST              34 (True)

439        1260 MAP_ADD                  1
           1262 STORE_FAST              14 (req)

457        1264 LOAD_CONST              57 ('User-Agent')
           1266 LOAD_GLOBAL             55 (NULL + user_agent)
           1276 CALL                     0
           1284 BUILD_MAP                1
           1286 STORE_FAST              15 (headers)

458        1288 LOAD_GLOBAL             57 (NULL + sorted)
           1298 LOAD_FAST               14 (req)
           1300 LOAD_ATTR               59 (NULL|self + items)
           1320 CALL                     0
           1328 LOAD_CONST              58 (<code object <lambda> at 0x7f4b06c29140, file " ", line 458>)
           1330 MAKE_FUNCTION            0
           1332 KW_NAMES                59 (('key',))
           1334 CALL                     2
           1342 STORE_FAST              16 (sorted_req)

459        1344 LOAD_CONST              60 ('')
           1346 LOAD_ATTR               61 (NULL|self + join)
           1366 LOAD_CONST              61 (<code object <genexpr> at 0x7f4b06d7fc30, file " ", line 459>)
           1368 MAKE_FUNCTION            0
           1370 LOAD_FAST               16 (sorted_req)
           1372 GET_ITER
           1374 CALL                     0
           1382 CALL                     1
           1390 STORE_FAST              17 (sig)

460        1392 LOAD_GLOBAL             63 (NULL + hashlib)
           1402 LOAD_ATTR               64 (md5)
           1422 LOAD_FAST               17 (sig)
           1424 LOAD_FAST                7 (secret)
           1426 BINARY_OP                0 (+)
           1430 LOAD_ATTR               67 (NULL|self + encode)
           1450 CALL                     0
           1458 CALL                     1
           1466 LOAD_ATTR               69 (NULL|self + hexdigest)
           1486 CALL                     0
           1494 STORE_FAST              18 (ensig)

461        1496 LOAD_FAST               18 (ensig)
           1498 LOAD_FAST               14 (req)
           1500 LOAD_CONST              62 ('sig')
           1502 STORE_SUBSCR

462        1506 LOAD_CONST              63 ('https://b-api.facebook.com/method/user.register')
           1508 STORE_FAST              19 (api_url)

463        1510 LOAD_FAST                4 (ses)
           1512 LOAD_ATTR               71 (NULL|self + post)
           1532 LOAD_FAST               19 (api_url)
           1534 LOAD_FAST               14 (req)
           1536 LOAD_FAST               15 (headers)
           1538 LOAD_GLOBAL             72 (proxies)
           1548 KW_NAMES                64 (('data', 'headers', 'proxies'))
           1550 CALL                     4
           1558 STORE_FAST              20 (response)

464        1560 LOAD_FAST               20 (response)
           1562 LOAD_ATTR               75 (NULL|self + json)
           1582 CALL                     0
           1590 STORE_FAST              21 (reg)

465        1592 LOAD_FAST               21 (reg)
           1594 LOAD_ATTR               77 (NULL|self + get)
           1614 LOAD_CONST              65 ('new_user_id')
           1616 CALL                     1
           1624 STORE_FAST              22 (uid)

466        1626 LOAD_FAST               21 (reg)
           1628 LOAD_ATTR               77 (NULL|self + get)
           1648 LOAD_CONST              66 ('session_info')
           1650 BUILD_MAP                0
           1652 CALL                     2
           1660 LOAD_ATTR               77 (NULL|self + get)
           1680 LOAD_CONST              67 ('access_token')
           1682 CALL                     1
           1690 STORE_FAST              23 (token)

467        1692 LOAD_FAST               22 (uid)
           1694 POP_JUMP_IF_FALSE      104 (to 1904)

468        1696 LOAD_GLOBAL             79 (NULL + lock_checker)
           1706 LOAD_FAST               22 (uid)
           1708 CALL                     1
           1716 STORE_FAST              24 (status)

469        1718 LOAD_FAST               24 (status)
           1720 LOAD_CONST              68 ('Locked')
           1722 COMPARE_OP              40 (==)
           1726 POP_JUMP_IF_FALSE       13 (to 1754)

470        1728 LOAD_GLOBAL              3 (NULL + print)
           1738 LOAD_CONST              69 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] \x1b[1;31mSUCCESSFULLY CHECKPOINT ID')
           1740 CALL                     1
           1748 POP_TOP
           1750 EXTENDED_ARG             2
           1752 JUMP_BACKWARD          713 (to 328)

472     >> 1754 LOAD_GLOBAL              3 (NULL + print)
           1764 LOAD_CONST              70 ('\r \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] UID    : ')
           1766 LOAD_FAST               22 (uid)
           1768 FORMAT_VALUE             0
           1770 BUILD_STRING             2
           1772 CALL                     1
           1780 POP_TOP

473        1782 LOAD_GLOBAL              3 (NULL + print)
           1792 LOAD_CONST              71 ('\r \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] PASS   : ')
           1794 LOAD_FAST                2 (pasw2)
           1796 FORMAT_VALUE             0
           1798 BUILD_STRING             2
           1800 CALL                     1
           1808 POP_TOP

474        1810 LOAD_GLOBAL              3 (NULL + print)
           1820 LOAD_CONST              72 ('\r \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] TOKEN  : ')
           1822 LOAD_FAST               23 (token)
           1824 FORMAT_VALUE             0
           1826 BUILD_STRING             2
           1828 CALL                     1
           1836 POP_TOP

475        1838 LOAD_GLOBAL              5 (NULL + linex)
           1848 CALL                     0
           1856 POP_TOP

476        1858 LOAD_GLOBAL             20 (ok)
           1868 LOAD_ATTR               81 (NULL|self + append)
           1888 LOAD_FAST               22 (uid)
           1890 CALL                     1
           1898 POP_TOP
           1900 EXTENDED_ARG             3
           1902 JUMP_BACKWARD          788 (to 328)

478     >> 1904 LOAD_GLOBAL              3 (NULL + print)
           1914 LOAD_CONST              69 (' \x1b[1;32m[\x1b[1;31m–\x1b[1;32m] \x1b[1;31mSUCCESSFULLY CHECKPOINT ID')
           1916 CALL                     1
           1924 POP_TOP

479        1926 LOAD_GLOBAL              5 (NULL + linex)
           1936 CALL                     0
           1944 POP_TOP
           1946 EXTENDED_ARG             3
           1948 JUMP_BACKWARD          811 (to 328)

418     >> 1950 END_FOR
           1952 RETURN_CONST             0 (None)

Disassembly of <code object <lambda> at 0x7f4b06c29140, file " ", line 458>:
458           0 RESUME                   0
              2 LOAD_FAST                0 (x)
              4 LOAD_CONST               1 (0)
              6 BINARY_SUBSCR
             10 RETURN_VALUE

Disassembly of <code object <genexpr> at 0x7f4b06d7fc30, file " ", line 459>:
459           0 RETURN_GENERATOR
              2 POP_TOP
              4 RESUME                   0
              6 LOAD_FAST                0 (.0)
        >>    8 FOR_ITER                14 (to 40)
             12 UNPACK_SEQUENCE          2
             16 STORE_FAST               1 (k)
             18 STORE_FAST               2 (v)
             20 LOAD_FAST                1 (k)
             22 FORMAT_VALUE             0
             24 LOAD_CONST               0 ('=')
             26 LOAD_FAST                2 (v)
             28 FORMAT_VALUE             0
             30 BUILD_STRING             3
             32 YIELD_VALUE              1
             34 RESUME                   1
             36 POP_TOP
             38 JUMP_BACKWARD           16 (to 8)
        >>   40 END_FOR
             42 RETURN_CONST             1 (None)
        >>   44 CALL_INTRINSIC_1         3 (INTRINSIC_STOPITERATION_ERROR)
             46 RERAISE                  1
ExceptionTable:
  4 to 42 -> 44 [0] lasti

"""

print(decoded)
