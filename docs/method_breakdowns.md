# Method Breakdowns

I use this page as a quick reference when I want to remember what a method expects, what it returns, and why it shows up in these notebooks.

## pandas

### `.head()`
- What it does: shows the first rows for a quick inspection
- Input type: DataFrame or Series
- Output type: same object type with the first rows
- Power/risk example: check whether the price and position columns look right before building PnL
- Common mistake: thinking it changes the underlying data
- Tiny code example: `df.head()`

### `.info()`
- What it does: prints column names, non-null counts, and dtypes
- Input type: DataFrame
- Output type: printed summary
- Power/risk example: confirm that price columns are numeric before calculating returns
- Common mistake: treating the printed summary like a returned DataFrame
- Tiny code example: `df.info()`

### `.shape`
- What it does: returns row count and column count
- Input type: DataFrame or Series
- Output type: tuple
- Power/risk example: check historical sample size before calculating VaR
- Common mistake: forgetting that `shape[0]` is rows
- Tiny code example: `rows, cols = df.shape`

### `.columns`
- What it does: returns the column index
- Input type: DataFrame
- Output type: pandas Index
- Power/risk example: check whether `loss` or `gross_margin` exists yet
- Common mistake: forgetting `.tolist()` when you want a plain Python list
- Tiny code example: `df.columns.tolist()`

### `.loc[]`
- What it does: selects by label or condition
- Input type: DataFrame or Series
- Output type: scalar, Series, or DataFrame
- Power/risk example: keep only COAST rows before comparing power prices
- Common mistake: using integer-position logic inside `.loc[]`
- Tiny code example: `df.loc[df["zone"] == "COAST", ["price", "position"]]`

### `.iloc[]`
- What it does: selects by integer position
- Input type: DataFrame or Series
- Output type: scalar, Series, or DataFrame
- Power/risk example: grab the latest observed price with `.iloc[-1]`
- Common mistake: using labels inside `.iloc[]`
- Tiny code example: `df.iloc[0]`

### `boolean filtering with `&``
- What it does: combines multiple row conditions
- Input type: boolean Series expressions
- Output type: filtered DataFrame or boolean Series
- Power/risk example: keep rows where `zone == "COAST"` and `rt_price > da_price`
- Common mistake: forgetting parentheses around each condition
- Tiny code example: `df[(df["zone"] == "COAST") & (df["rt_price"] > df["da_price"])]`

### `.shift()`
- What it does: moves values so I can line up the prior observation
- Input type: Series
- Output type: Series
- Power/risk example: line up yesterday's price before calculating price change
- Common mistake: forgetting the first shifted row becomes missing
- Tiny code example: `df["prev_price"] = df["price"].shift(1)`

### `.diff()`
- What it does: subtracts the previous value from the current value
- Input type: Series
- Output type: Series
- Power/risk example: build price change before PnL
- Common mistake: using it across mixed commodities without grouping first
- Tiny code example: `df["price_change"] = df["price"].diff()`

### `.pct_change()`
- What it does: calculates simple return
- Input type: Series
- Output type: Series
- Power/risk example: build returns for volatility and correlation
- Common mistake: forgetting to drop the first missing value when needed
- Tiny code example: `returns = df["price"].pct_change()`

### `.dropna()`
- What it does: removes missing rows
- Input type: Series or DataFrame
- Output type: same object type without missing rows
- Power/risk example: clean returns before volatility or correlation
- Common mistake: dropping rows too early and losing alignment you still need
- Tiny code example: `returns = df["price"].pct_change().dropna()`

### `.std()`
- What it does: calculates standard deviation
- Input type: numeric Series
- Output type: scalar
- Power/risk example: estimate return volatility for VaR or Monte Carlo
- Common mistake: applying it to price levels instead of returns
- Tiny code example: `volatility = returns.std()`

### `.mean()`
- What it does: calculates the average
- Input type: numeric Series
- Output type: scalar
- Power/risk example: estimate average return or expected margin
- Common mistake: using the mean when the task really needs a percentile
- Tiny code example: `avg_return = returns.mean()`

### `.quantile()`
- What it does: returns a percentile from a pandas object
- Input type: Series
- Output type: scalar
- Power/risk example: find a downside gross margin percentile
- Common mistake: mixing pandas `.quantile(0.95)` with NumPy `np.percentile(..., 95)`
- Tiny code example: `losses.quantile(0.95)`

### `.corr()`
- What it does: measures linear co-movement
- Input type: DataFrame or two Series
- Output type: correlation matrix or scalar
- Power/risk example: estimate how power and gas returns move together before a joint simulation
- Common mistake: calculating correlation on raw price levels when returns are the intended model input
- Tiny code example: `returns_df.corr()`

### `.cov()`
- What it does: measures joint variability with scale
- Input type: DataFrame or two Series
- Output type: covariance matrix or scalar
- Power/risk example: build portfolio variance and volatility from return covariance
- Common mistake: forgetting to convert the matrix to NumPy before matrix multiplication
- Tiny code example: `cov_matrix = returns_df.cov()`

### `.groupby()`
- What it does: splits the data into groups before calculation
- Input type: DataFrame or Series plus a grouping key
- Output type: grouped object
- Power/risk example: calculate price changes separately for power and gas
- Common mistake: forgetting to group before using `.diff()` or `.pct_change()` on mixed commodities
- Tiny code example: `df.groupby("commodity")["price"].diff()`

### `.agg()`
- What it does: applies named summary calculations
- Input type: grouped object
- Output type: DataFrame
- Power/risk example: summarize total pnl and worst loss by commodity
- Common mistake: losing track of output column names
- Tiny code example: `df.groupby("commodity").agg(total_pnl=("pnl", "sum"))`

### `.rolling()`
- What it does: creates a moving window calculation
- Input type: ordered Series or DataFrame
- Output type: rolling object or derived Series
- Power/risk example: compute rolling volatility for a quick stability check
- Common mistake: forgetting that early rows stay missing until the window fills
- Tiny code example: `returns.rolling(5).std()`


## numpy

### `np.log()`
- What it does: takes the natural logarithm
- Input type: scalar, array, or numeric Series values
- Output type: same shape numeric output
- Power/risk example: build log returns with `log(price / prev_price)`
- Common mistake: trying to take logs of non-positive values
- Tiny code example: `np.log(price / prev_price)`

### `np.where()`
- What it does: chooses one value when a condition is true and another when false
- Input type: condition plus true and false values
- Output type: NumPy array
- Power/risk example: create a breach flag when loss exceeds VaR
- Common mistake: reversing the good and bad outcomes
- Tiny code example: `np.where(losses > var_95, 1, 0)`

### `np.percentile()`
- What it does: returns a percentile from numeric data
- Input type: array-like and a percentile from 0 to 100
- Output type: scalar or array
- Power/risk example: calculate historical VaR, Monte Carlo VaR, or GMaR downside percentile
- Common mistake: passing `0.95` instead of `95`
- Tiny code example: `np.percentile(losses, 95)`

### `np.sqrt()`
- What it does: takes the square root
- Input type: scalar or array
- Output type: scalar or array
- Power/risk example: scale volatility by `sqrt(time)` or turn variance into volatility
- Common mistake: taking the square root of a negative number created by a formula bug
- Tiny code example: `np.sqrt(portfolio_variance)`

### `np.random.seed()`
- What it does: resets the random number generator so draws repeat
- Input type: integer seed
- Output type: no return value
- Power/risk example: make Monte Carlo practice reproducible
- Common mistake: setting the seed after generating the shocks
- Tiny code example: `np.random.seed(42)`

### `np.random.normal()`
- What it does: draws normal random values
- Input type: optional mean, standard deviation, and size
- Output type: scalar or array
- Power/risk example: generate random shocks for simulated returns or load
- Common mistake: forgetting `size=` when you need many draws
- Tiny code example: `np.random.normal(size=1000)`

### `np.random.multivariate_normal()`
- What it does: draws correlated random vectors directly from a mean vector and covariance matrix
- Input type: mean vector, covariance matrix, and size
- Output type: 2D array
- Power/risk example: simulate multiple correlated market factors in one step
- Common mistake: passing a correlation matrix when the function expects covariance
- Tiny code example: `np.random.multivariate_normal([0, 0], cov_matrix, size=1000)`

### `np.linalg.cholesky()`
- What it does: factorizes a positive definite matrix into a lower-triangular matrix
- Input type: square matrix
- Output type: square matrix
- Power/risk example: turn independent shocks into shocks that follow historical correlation
- Common mistake: applying it to the raw price table instead of a return correlation or covariance matrix
- Tiny code example: `L = np.linalg.cholesky(corr_matrix)`

### ``@` matrix multiply`
- What it does: performs matrix multiplication
- Input type: arrays with aligned dimensions
- Output type: array or scalar
- Power/risk example: calculate portfolio variance or map independent shocks through a Cholesky factor
- Common mistake: using `*` when matrix multiplication is required
- Tiny code example: `weights.T @ cov_matrix @ weights`

### `.to_numpy()`
- What it does: converts pandas data to a NumPy array
- Input type: Series or DataFrame
- Output type: NumPy array
- Power/risk example: move a covariance matrix from pandas into matrix math
- Common mistake: forgetting that labels disappear after conversion
- Tiny code example: `cov_matrix.to_numpy()`


## scipy

### `scipy.stats.norm.ppf()`
- What it does: converts a cumulative probability into the matching standard normal cutoff
- Input type: probability between 0 and 1
- Output type: scalar
- Power/risk example: get the z-score for 95% or 99% parametric VaR
- Common mistake: passing `95` instead of `0.95`
- Tiny code example: `norm.ppf(0.95)`


## matplotlib

### `plt.figure()`
- What it does: starts a new figure
- Input type: optional size arguments
- Output type: figure object
- Power/risk example: keep payoff charts and histograms separate
- Common mistake: plotting several exercises on one figure by accident
- Tiny code example: `plt.figure(figsize=(8, 4))`

### `plt.plot()`
- What it does: draws a line chart
- Input type: x and y values
- Output type: line artist
- Power/risk example: plot price history, simulation paths, or payoff diagrams
- Common mistake: plotting too many paths without limiting what you show
- Tiny code example: `plt.plot(df["date"], df["price"])`

### `plt.hist()`
- What it does: draws a histogram
- Input type: numeric Series or array
- Output type: histogram artists
- Power/risk example: plot return, loss, margin, or payoff distributions
- Common mistake: passing a full DataFrame instead of one numeric Series or array
- Tiny code example: `plt.hist(losses, bins=30)`

### `plt.scatter()`
- What it does: draws a scatterplot of paired observations
- Input type: x and y values
- Output type: scatter artists
- Power/risk example: compare independent and correlated shocks
- Common mistake: using arrays with mismatched lengths
- Tiny code example: `plt.scatter(z[:, 0], z[:, 1])`

### `plt.axvline()`
- What it does: draws a vertical reference line
- Input type: x position
- Output type: line artist
- Power/risk example: mark VaR or Expected Shortfall on a histogram
- Common mistake: placing the line on the wrong variable or wrong sign convention
- Tiny code example: `plt.axvline(var_95, linestyle="--")`

### `plt.fill_between()`
- What it does: shades the region between two curves
- Input type: x values, lower series, and upper series
- Output type: filled region artist
- Power/risk example: create a fan chart percentile band
- Common mistake: forgetting `axis=1` when calculating percentiles across simulations
- Tiny code example: `plt.fill_between(range(len(p5)), p5, p95, alpha=0.2)`

### `plt.title()`
- What it does: sets the chart title
- Input type: string
- Output type: text object
- Power/risk example: state whether the chart is prices, losses, or payoffs
- Common mistake: leaving a chart unlabeled
- Tiny code example: `plt.title("Loss Distribution")`

### `plt.xlabel()`
- What it does: sets the x-axis label
- Input type: string
- Output type: text object
- Power/risk example: label price, date, step, or loss clearly
- Common mistake: forgetting the chart still needs context even when the data is correct
- Tiny code example: `plt.xlabel("Loss")`

### `plt.ylabel()`
- What it does: sets the y-axis label
- Input type: string
- Output type: text object
- Power/risk example: show whether the vertical axis is frequency, price, or payoff
- Common mistake: using a generic label that does not match the plotted variable
- Tiny code example: `plt.ylabel("Frequency")`

### `plt.legend()`
- What it does: shows series labels on the chart
- Input type: optional label settings
- Output type: legend artist
- Power/risk example: distinguish starting price, VaR line, ES line, or percentile paths
- Common mistake: forgetting to add labels before calling the legend
- Tiny code example: `plt.legend()`

### `plt.grid()`
- What it does: adds a background grid
- Input type: boolean or formatting options
- Output type: grid configuration
- Power/risk example: make path charts and histograms easier to read
- Common mistake: using a heavy grid that overpowers the data
- Tiny code example: `plt.grid(True)`

### `plt.show()`
- What it does: renders the figure output
- Input type: no arguments required in simple use
- Output type: displayed figure
- Power/risk example: finish each chart cell cleanly in Jupyter
- Common mistake: forgetting to call it after building the chart
- Tiny code example: `plt.show()`
