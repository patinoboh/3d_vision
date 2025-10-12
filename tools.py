import numpy as np
import matplotlib.pyplot as plt

def line2segment( bb, l ):
    b1 = bb[0] # need not be sorted
    b2 = bb[1]

    dx = abs( b2[0] - b1[0] )
    dy = abs( b2[1] - b1[1] )

    u1 = np.ones( (l.shape[0],2) )
    u2 = np.ones( (l.shape[0],2) )

    one = False
    if len( l.shape ) == 1:
        l = np.array( [ l ] )
        one = True

    for i in range( 0, l.shape[0] ):
        x1 = b1[0]
        y1 = ( - l[i,0] * b1[0] - l[i,2] ) / l[i,1];

        x2 = b2[0]
        y2 = ( - l[i,0] * b2[0] - l[i,2] ) / l[i,1];

        x3 = ( - l[i,1] * b1[1] - l[i,2] ) / l[i,0];
        y3 = b1[1]

        x4 = ( - l[i,1] * b2[1] - l[i,2] ) / l[i,0];
        y4 = b2[1]

        # the following is > 1 outside the interval, = 1 inside
        d1 = ( abs( y1 - b1[1] ) + abs( y1 - b2[1] ) ) / dy;
        d2 = ( abs( y2 - b1[1] ) + abs( y2 - b2[1] ) ) / dy;
        d3 = ( abs( x3 - b1[0] ) + abs( x3 - b2[0] ) ) / dx;
        d4 = ( abs( x4 - b1[0] ) + abs( x4 - b2[0] ) ) / dx;

        d = [ d1, d2, d3, d4 ]
        x = [ x1, x2, x3, x4 ]
        y = [ y1, y2, y3, y4 ]

        inx = np.argsort( d )

        if d[ inx[1] ] > 1.001: # line is completely outside
            u1[i,:] = ( np.nan, np.nan )
            u2[i,:] = ( np.nan, np.nan )
        else:
            u1[i,:] = ( x[ inx[0] ], y[ inx[0] ] )
            u2[i,:] = ( x[ inx[1] ], y[ inx[1] ] )

    if one:
        return u1[0], u2[0]
    else:
        return u1, u2

def mkfig( num=None, geom=None, title=None ):
    if num==None:
        fig = plt.figure()
    else:
        fig = plt.figure( num )

    plt.clf()

    if geom != None:
        m = plt.get_current_fig_manager()
        if hasattr( m, 'window' ):
            if hasattr( m.window, 'setGeometry' ):
                m.window.setGeometry( geom[0], geom[1], geom[2], geom[3] )

    if title != None: plt.title( title )

    return fig
