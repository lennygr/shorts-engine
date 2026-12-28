# istanti.py <progetto> [frazione] : un istante per inquadratura, per controllare la regia
import sys; sys.path.insert(0,sys.argv[1]); import regia as g
q=float(sys.argv[2]) if len(sys.argv)>2 else .6; I=g.INIZI+[g.DUR]; print(','.join(str(round(I[i]+(I[i+1]-I[i])*q,2)) for i in range(len(I)-1)))
