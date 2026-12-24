# Fully Qualified Named

import apps.desk.alpha as alpha
import apps.desk.beta as beta
import apps.mobile.omega as omega
import apps.web.delta as delta

alpha.fun1()
beta.fun2()
delta.fun3()
omega.fun4()



# Relative Name
from apps.desk.alpha import fun1
from apps.desk.beta import fun2
from apps.web.delta import fun3
from apps.mobile.omega import fun4



fun1()
fun2()
fun3()
fun4()
