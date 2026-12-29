
def price(c, y, n, redemption = 100, m = 2):
    """Prices the bond based on <y> yield, <c> coupon rate, <n> payments. The function
    assumes <redemption> == 100 so the bond is redeemed at maturity. <m> is the payments per annum, set to 2 as common
    for US corporate bonds
    """
    r = y / m
    coupon = 100 * c / m
    pv = sum(coupon / (1 + r)**k for k in range(1, n+1))
    return pv + redemption/(1 + r)**n


def solve_yield(p, c, n, redemption = 100, lo = -0.5, hi = 1.0):
    """Solve for the yield estimate based off the bond's <p> price, <c> coupon rate, and <n> payments. The function
    assumes <redemption> == 100 so the bond is redeemed at maturity. The function also relies on a reasonable
    assumption that the yield is within -50% to +100% range.
    """
    for _ in range(100):
        mid = (lo + hi) / 2 #   bisection
        if price(c, mid, n, redemption) > p:
            lo = mid    #   yield too low
        else:
            hi = mid
    return mid
