import numpy as np

def monte_carlo(S_0, sigma, T, K, r, N):

    np.random.seed(42)

    Z = np.random.normal(0, 1, size=N)
    S_T = S_0 * np.exp((r-1/2*(sigma**2))*T+sigma*np.sqrt(T)*Z)
    X = np.exp(-r*T)*np.maximum(S_T - K, 0)
    price = np.mean(X)

    return price

def main():
    S_0 = 10
    sigma = 0.2
    T = 1
    K = 10
    r = 0.02
    N = 1_000_000

    print(monte_carlo(S_0, sigma, T, K, r, N))
    return 0

if __name__ == "__main__":
    main()