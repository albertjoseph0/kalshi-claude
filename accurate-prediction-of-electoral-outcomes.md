# ACCURATE PREDICTION OF ELECTORAL OUTCOMES

DHRUV MADEKA

###### Abstract.

We present novel methods for predicting the outcome of large elections. Our first algorithm uses a diffusion process to model the time uncertainty inherent in polls taken with substantial calendar time left to the election. Our second model uses Online Learning along with a novel ex-ante scoring function to combine different forecasters along with our first model. We evaluate different density based scoring functions that can be used to better judge the efficacy of forecasters.

## 1. Motivation

Models of the presidential election are many and varied, each with it’s own focus. There is a vast literature on methods to forecast the presidential elections. Models include those based on fundamental factors *[5]*, Bayesian methods *[7]*, and prediction markets *[4]*. Other models including the popular FiveThirtyEight *[15]* combine multiple predictions through hybrid models which combine polls with other data. However, each of these methods suffers the same flaw, they donot incorporate the time uncertainty of the outcome. Using the same distribution at every point in time excludes the fact that a measurement made with greater calendar time to the election has more uncertainty than one made closer to the election (this is because, in filtration terms, a large amount of uncertainty can still be realized).

Consider Figure [1], which shows the FiveThirtyEight probability time series. They report a 90% probability in August, and a 55% probability in October. If a forecaster truly believes that the probabilities move this much, then he should report 50% (A rigorous proof and better elucidation of this can be seen in *[16]*). The greater the calendar time to the Election (or Event) the greater time there is for uncertainty to be realized. The absence of this time component of uncertainty renders the model unstable. We propose a simple model, which utilizes a Brownian Motion with volatility. The Brownian Motion is a continous time stochastic process whose variance grows linearly with time. As a result, the greater the calendar time the more the uncertainty in the final realization. Inspired by the seminal CAPM

DHRUV MADEKA

![img-0.jpeg](img-0.jpeg)
FIGURE 1. FiveThirtyEight reported a  $90\%$  probability in August, and a  $55\%$  in October.

Model in Finance, we propose a CAPM Model for the elections, treating each of the 50 states as a stock and the national popular vote as the market.

Second, we address the notion of comparing forecasters. The conventional method used, the Brier Score, fails to capture different aspects of forecasts that distinguish a skilled forecaster from an unskilled one. We propose the use of two methods to compare forecasters according to the density reported rather than just the probability. However, all of these comparisons are ex-post, namely they rely on the realization of the event. Ideally, we would like to be able to compare forecasters before the event so that we may trade the prediction markets on the event. We use an ex-ante method to compare forecasters in terms of a trading strategy, and then apply this combination to the US Election Betting Market. Our online mixture performs better than most experts.

# 2. PRELIMINARIES

# 2.1. Brownian Motion.

We work on a filtered probability space  $(\Omega, \mathcal{F}, \mathbb{F} = (\mathcal{F}_t)_{(0 \leq t \leq T)}, \mathbb{P})$ . We define a Brownian Motion  $W(\omega)_t$  in the following way:

Definition 1. Any continuous time stochastic process  $W(t): t \geq 0$  is a brownian motion if it has the following properties [6]:

- For $t_{1}\leq t_{2}\leq...\leq t_{n}0$

$W(t_{n})-W(t_{n-1}),...,W(t_{2})-W(t_{1}),W(t_{1})-W(t_{0})$

are independent
- $W(t)-W(s)$ is distributed $\mathcal{N}(0,\sqrt{t-s})$ for $0\leq s<t$; where $\mathcal{N}(\mu,\sigma)$ is the Normal Distribution with mean $\mu$ and variance $\sigma^{2}$
- the process $W(t):t\geq 0$ has almost surely continuous paths

### 2.2. Proper Scoring Functions

Following *[12]*, consider $(\Omega,\mathcal{F},\mathbb{F}=(\mathcal{F}_{t})_{(0\leq t\leq T)},\mathbb{P})$, where $\mathbb{P}$ defines a convex class of probability measures on $\Omega$. A probabilistic forecast is any probability measure $P\in\mathbb{P}$. A scoring function is any extended real-valued function $S:\mathbb{P}\times\Omega\to\bar{R}$ such that $S(P,.)$ is integrable for all $\mathcal{P}$ in $\mathbb{P}$. We define the expected score under Q as:

$S(P,Q)=\int S(P,\omega)dQ(\omega)$

A scoring function is said to be strictly proper relative to $\mathcal{P}$ if:

$S(Q,Q)\geq S(P,Q)$

$\forall P,Q\in\mathbb{P}$. It is strictly proper if the equality holds if and only if $P=Q$.

### 2.3. Construction of Proper Scoring Functions

We know, from *[2]*, that a characterization of a Bregman Divergence is that:

(1) $\underset{Q\in G}{\text{argmax}}\ \mathbb{E}[-D_{f}(P,Q)]=\mathbb{E}[P|G]$

But, for a scoring function, where the forecaster reports Q, and his true probability measure is P, we have that:

$\underset{Q\in\mathbb{P}}{\text{argmax}}\ \mathbb{E}[S(\mathbbm{1}_{\omega},Q)]=\mathbb{E}[\mathbbm{1}_{\omega}|\mathcal{F}]=P$

Hence, it is always optimal for a forecaster to report his true density function P. Thus, a proper scoring function is equal to the negative of some Bregman Divergence. But we know *[3]* that to construct a Bregman Divergence, we only need to pick a strictly convex function f and write:

$S(P,Q)=f(p)-f(q)-\langle\nabla f(q),p-q\rangle$

where $\nabla f(q)$ denotes the sub-gradient of f at q.

## 3. Models

### 3.1. CAPM Model

Our model follows the intuition of the Nobel prize winning Capital Asset Pricing Model introduced by Treynor *[17]* *[18]* and Sharpe *[14]*. We treat each state as a stock with the national popular vote playing the role of the market. To calibrate this model, we consider over 1000 polls that are obtained from RealClearPolitics and model each state’s popular vote as a GAM with the single factor being the national polls. Once each state has been calibrated, we treat the market as a continuous time stochastic process which can take any number of values over the remaining period. Simulating from this model and for each state specific noise, we obtain a number of possible scenarios for each state. The computation of the electoral votes won by each candidate generates a winner for each scenario.

Consider an election with two candidate $c_{i}:i\in\{1,2\}$. At each time $t$ we denote the popular vote spread of candidate $c_{1}$ in each state by $S^{i}_{t}$ for $i\in[1,50]$ and denote by $M_{t}$ the national popular vote spread (at $t$). For each state, we assume that the spread follows the model:

(2) $S^{i}_{t}=\beta^{i}\phi(M^{i}_{t})+\epsilon^{i}$

where $\phi$ is some well-behaved function (in our case a non-parametric regression).

Note, that unlike the traditional CAPM model, our equation is in levels rather than returns. This is mainly done to avoid the noise created by multiple polls which are very close to each other. We also make the assumption that the $\beta^{i}$ in 2 does not depend on time, although a Kalman filter type methodology could easily be used to incorporate this into the model. We model the national popular vote in the following way:

(3) $dM_{t}=(\sigma^{\text{samp}}+\sigma^{M})dW_{t}$

where $W_{t}$ denotes a canonical Brownian motion defined on the space $\Omega\equiv\mathcal{C}_{0}([0,T],\mathbb{R})$, where $T$ denotes the time of the election. We further assume that the white noise $\epsilon^{i}\sim\mathcal{N}(0,\sigma^{i})$.

We use Ordinary Least Squares Regression to calibrate the $\beta^{i}$ for each state and analyze the standard deviation of the residuals to obtain $\sigma^{i}$. The data methodology is reviewed in Section 6. We use the standard deviation of the national spread as our best estimate for $\sigma^{m}$. To forecast, we simulate 10000 paths of the brownian motion $W_{t}$ and for each path we simulate 50 state specific noises $\epsilon^{i}$. Doing this allows us to obtain a popular vote estimate for each state $i$ in each simulation $j\in[1,M]$ which we denote by $S_{T}^{ij}$. Converting the popular vote in each state to an electoral vote enables us to obtain a winner for each election.

We define the probability of winning each state (i) as:

$\mathbb{P}_{i}^{c_{1}}:=\frac{\sum\limits_{j=1}^{M}\mathbbm{1}_{S_{T}^{ij}>0.5}}{M}$ (for $i\in[1,50]$)

Denote by $\text{Elec}^{j}$ as the total number of electoral votes for candidate 1 in simulation $j$. Thus $\text{Elec}^{j}:S_{T}^{j}\rightarrow\mathbb{N}$ and denote $\mathbb{P}^{c_{1}}$ as the probability of candidate $c_{1}$ winning the election, where:

(4) $\mathbb{P}^{c_{1}}:=\frac{\sum\limits_{j=1}^{M}\mathbbm{1}_{\text{Elec}^{j}\geq 270}}{M}$

The time series of probabilities can be seen in Figure 21. The simulations can be seen in Figure 22.

DHRUV MADEKA

# 3.2. Bayesian Methods.

3.2.1. Robust Regression. For our first advanced model, we assume a similar CAPM structure. However, we additionally postulate that:

$$
\alpha^ {i} \sim \mathbf {N} (\alpha^ {O L S}, \sigma^ {\alpha})
$$

$$
\beta^ {i} \sim \mathbf {N} (\beta^ {O L S}, \sigma^ {\beta})
$$

$$
\sigma^ {i} \sim | \mathbf {N} (0, \sigma^ {\epsilon^ {i}}) |
$$

$$
\mu^ {i} = \alpha^ {i} + \beta^ {i} M _ {T}
$$

$$
S _ {T} ^ {i} \sim \text {StudentT} (\mu^ {i}, \sigma^ {i}, \nu = 3)
$$

Where  $\sigma^{\alpha} = 0.01$  and  $\sigma^{\beta} = 1$ . Finally, we simulate  $M_T$  as a Brownian Motion, and draw from the predictive distribution of  $S_T^i$  for the state-specific noise. An example of this can be seen in Figure 23. The simulations can be seen in Figure 24.

![img-1.jpeg](img-1.jpeg)
FIGURE 2. Using the Bayes Ball Algorithm we can see that each node is influenced by the others through the posterior distribution of the shared hyperparameter.

3.2.2. Hierarchical Regression. A potential model, is to assume the Graphical Structure in Figure 2.

We can sample our State Level noise from this model, and use the Bachelier Process to simulate the Market.

## 4. Evaluation of Forecasters

The traditional way of evaluating a forecaster is the Brier Score. Which is defined, for a realizations $\omega_{t}$ and a sequence of probabilities $p_{t}$ as:

(5) $\text{Brier}(\text{T})=\sum_{t=1}^{T}(\omega_{t}-p_{t})^{2}$

The Brier Score is proper *[12]* and the lower the value the better. A perfect forecaster would have a Brier Score of 0.

However, we consider a simple example, where two forecasters are asked to give a probability an event $o$, whose true probability is $\frac{1}{10}$, will happen every day. Forecaster A provides a constant probability of $0$ while forecaster B provides a constant probability of $\frac{1}{4}$. If both provide the same constant probability for 100 time periods, $\text{Brier}(\text{A})$ = 1, while $\text{Brier}(\text{B})$ = 2.25. It is not clear whether providing a zero probability for a low probability event is optimal. Thus, we need better tail event behaviour. This motivates the log-likelihood.

(6) $\text{Log Likelihood}(\text{T})=\sum_{t=1}^{T}log(\omega_{t}p_{t}+(1-p_{t})(1-\omega_{t}))$

As in 20, we see that the Log Likelihood goes parabolically to infinity at the tails, while the Brier/Selten Scores become flat.

### 4.1. Density Comparison

Both the Brier and the Selten score however provide an incomplete picture. Consider the US Election of 2016, where the two most publicized forecasters were Nate Silver and Dr. Sam Wang. Nate Silver gave Hillary Clinton a ( 70%) chance to win, while Dr. Wang gave her $>99.999\%$. While the realization was 232 EV for Clinton, a question begs a subtle response, what if Clinton had won in a Reagan-esque landslide (say with $\geq 489EV$), the Brier and Log Likelihood would say that Dr. Wang was the better forecaster. However, a look at the histogram begs to differ:

We propose two methods to evaluate forecasters based on their histogram.

#### 4.1.1. Selten Score

DHRUV MADEKA

![img-2.jpeg](img-2.jpeg)
(A) Princeton Election Consortium

![img-3.jpeg](img-3.jpeg)
(B) FiveThirtyEight
FIGURE 3. The Histograms reveal that 538 had assigned more probability to a Clinton Landslide than PEC.

The first, the Selten Score *[13]*, is equivalent of taking the Brier Score in each bin of the Histogram. We treat each bin independently. We know from *[11]* that the maximum of a sum of functions is equivalent to the sum of maximums. As a result, the Selten Score is proper.

For $N$ bins in the Histogram, each assigned a probability $p_{i}$, with a realization $\omega\in i^{*}$, we have:

$\text{Selten Score}$ $=1-\sum_{i=1}^{N}(\omega_{i}-p_{i})^{2}$
$=2p_{i^{*}}-\sum_{i=1}^{N}p_{i}^{2}$

We interpret this as a score that rewards assigning a high probability to the correct bin ($2p_{i}^{*}$) and penalizes the forecaster for having too spread out of a distribution ($\sum_{i=1}^{N}p_{i}^{2}$).

#### 4.1.2 CDF Score

The Selten Score takes no account of the topology of the different bins. In order to account for this topology, we propose to use a different scoring function, which looks at the Brier Score above or below each level. The Daily Kos methodology that uses Binomial Models as priors, lends itself to producing spikes in the EV Histogram (see 12). Thus even though the results are similar to the Princeton Election Consortium (see Figure 13), the Selten 11 Score penalizes it as the topology of the bins is not factored into the calculation. Two forecasters who gave the the entire probability mass to a single bin (say 226 and 538) would have the same Selten score, even though the result was 227 EV. We seek a scoring function that factors this topology into account.

$\text{CDF Score}(F,\omega)=\int(F(x)-\mathbbm{1}_{x\geq\omega})^{2}dx$

A proof for the propriety of this scoring function is given in Appendix A. The results for each model on each scoring function is given in Appendix C.

#### 4.1.3. Comparison of Different Scoring Functions

As seen in Figure 20, the behaviour of diffferent scoring functions becomes very important in the tails. While the Selten/Spherical/Brier become flat, the log moves parabolically to $-\infty$, which makes it hypersensitive to low probability events, while the Selten/Spherical/Brier are undersensitive. Once again, we see the benefit of the CDF Score, as it moves linearly to $-\infty$.

## 5. Trading Score and Online Learning

All of the forecasts given above are ex-post forecasts, i.e., they require the realization of an event. However, in many cases, such as Election Modelling, we would like to judge the efficacy of forecasters before the realization of the event so that we may combine them to create an optimal mixture of forecasts.

For this purpose, we propose the trading score. Consider 2 forecasters predicting a binary event, we assume each posts a time series of forecasts $a_{t}$ and $b_{t}$ respectively. Assume each day each forecasters take a position that is proportional to their distance from a reference level $s_{t}$. This can be the betting market (see Appendix C for results) or the average of the 2 forecasters. Given that each forecaster takes a position everyday (bought at the betting market or at the average), we can re-evaluate the value of this position everyday and treat the cumulative P&L as an online scoring function. Finally, on a realization of an event, we either settle at the betting market (which converges to the 0 or 1) or at the realization of (0 or 1). See Appendix B for a proof.

Using the trading score, with the betting market as a reference, we employ the weighted majority algorithm, with the trading score and the quadratic loss (brier score) as the Loss function in each case. At each date, we take a position relative to our prediction and then backtest this position over all available time periods. Finally, we look at the entire profit and loss of the algorithm that buys and sells the betting market as its predicted price.

For $N$ experts, our weights are initialized $w_{0,i}=\frac{1}{N}$, for $i\in[1,N]$, and updated as follows:

$w_{t+1}\leftarrow w_{t}e^{-\eta L(\hat{y}_{t,i},y_{t})}$

with the prediction at each round being:

ELECTION METHODOLOGIES

$$
\hat {y} _ {t} = \frac {\sum_ {i = 1} ^ {N} w _ {t , i} y _ {t , i}}{\sum_ {i = 1} ^ {N} w _ {t , i}}
$$

where  $\mathrm{L}$  denotes the cumulative loss of each expert. [9] derive a bound on the Regret upto time  $\mathrm{T}$  and show that for

$$
\eta = \sqrt {\frac {8 \log N}{T}}
$$

$$
\Longrightarrow \operatorname {R e g r e t} (T) \leq \sqrt {\frac {T}{2} \log N}
$$

6. Data Methodology for the 2016 Presidential Election

The data for both the national and state polls is obtained from RealClearPolitics. The for each polls consists of the following attributes:

- Name of the Pollster
- State (= US for National Polls)
- Sample Size
- Sample Type $\in$ [Registered Voters, Likely Voters, All]
- Trump %
- Clinton %
- Johnson %
- Stein %

Using this data, we assume WLOG that $c_{1}$ = Clinton % and proceed to use $S^{i}_{t}=\text{Clinton}^{i}_{t}-\text{Trump}^{i}_{t}\%$ as the primary variable to model. We choose to model only the Democratic and Republican candidate as the leading independent Gary Johnson shows his highest poll % in a New Mexico poll conducted by the Albuquerque Journal *[1]*, where Clinton still leads by 11 %. Though it should be noted here that Johnson winning New Mexico can create many more scenarios of an electoral deadlock, in which case the state popular vote is no longer an accurate way to forecast the winner of the election. A more detailed methodology would allow for a fat tail where this is possible.

### 6.1. Missing States

Numerous states are either not featured in the poll database or contain fewer than 4 points, making any inference with them extremely dubious.

The following states lacked sufficient data to do any analysis:

- Alabama
- Alaska
- Hawaii
- Kentucky
- Montana
- Nebraska
- North Dakota
- Oklahoma
- South Dakota
- Tennessee
- West Virginia
- Wyoming
- Washington D.C.

As a result, to compound the data we used the state’s popular vote spread for the party associated with candidate $c_{1}$ in each election going back to 1976 along with the national popular vote spread for that year.

### 6.2. Asynchronity in State and National Polls

As a result of sparse data in each state, there may not be state and national polls available in each time period, or alternately there may be multiple national polls within the same period. To deal with this we calibrate a non-parametric regression with a

ELECTION METHODOLOGIES

Gaussian Kernel to the national poll. The chosen bandwidth is 5.0, which is determined empirically.

This methodology may be criticized for its naivety. And in fact, most other public methodologies [15] weight each poll by some measure of its quality. However, a recent paper [10] surveys the long history of aggregating polls and questions whether weighting by accuracy measures is relevant when the error arises from multiple sources (not just sampling error). The paper posits that it may be just as, if not more, appropriate to aggregate using a simple weighted average.

![img-4.jpeg](img-4.jpeg)
FIGURE 4. Plot of the non-parametric regression for the Clinton (Candidate C1) Spread. The dots represent the actual polls, while the line represents the smoothed aggregation used.

6.3. Modeller Data. In order to compile the experts, we scraped the forecasts made publicly available for the following forecasters:

- FiveThirtyEight (Now/Plus/Polls' Models)
- Huffington Post
- New York Times

- Princeton Election Consortium
Daily Kos

Additionally, we use the CAPM and Option Market Models we have created as our 5th and 6th experts. We use the data provided by [8].

DHRUV MADEKA

# 7. RESULTS

As we see in Figure 5, the CAPM and the Online Learning Model performed better than everyone except the FiveThirtyEight, the Betting Market, the CAPM and the Option Market Model. The additional noise in the CAPM Model also helped it perform very well. In a state average, we see that predicting OH, FL, IA, NC and AZ correctly from early on made the CAPM perform very well. An Electoral Vote weighted average shows that the CAPM performed best.³

Finally, the log damages the Princeton Election Consortium as they reported 100% probabilities for Clinton winning. The same applies for Daily Kos in the State-wise and EV weighted averages.

We see the flaw in the Selten Score 11 as the DK Histogram in Figure 12 has spikes as an artifact of the modelling technique, which the Selten ignores. The CDF Score 14 on the other hand shows that the two are really comparable.

The Online Learning Algorithm performs very well, 16 but is unable to overcome the fact that most experts were sure about Clinton and there was a strong discontinuity in the betting market towards the end. In terms of Scoring Functions, it performed much better than most algorithms, and was comparable to the CAPM Model.

The trading score performed much better than a conventional quadratic score (see Figure 18) but was more bullish than the quadratic score (see Figure 17). As a result, the final P&amp;L was slightly worse. The MSE (see Figure 19) for predicting the betting market was lower for the Online Algorithms than for any modeller except 538⁴. We once again see that there are some issues to be sorted out, while the trading score does solve the ex-ante, ex-post problem, it does not provide a good reference when no market is available. Martingality of prices by the No-Arbitrage Theorems imply that the average is not a good reference⁵

The option methodology does not have a clean way to select securities. Trump's rhetoric allowed us to interpret the USDMXN peso correctly, but there exists no clean way to select securities. This would be an ideal task for further machine learning research.

³It is not clear that advanced Bayesian methods are helpful here. The probabilities provided by the Student T regression as well as the Hierarchical Model were very similar to the CAPM Model. If we study the histogram in Figure 24, it is not clear that fat-tailed distributions are relevant here, unless we believe there are non-trivial probabilities of a landslide.

⁴As a footnote, it's not clear that the betting markets, like all of us are not just following 538.

⁵Since by linearity of expectation, taking an equally weighted average should be ideal, and by the Martingale property the best guess of the future value is the current value.

Finally, to improve the Online Learning Algorithms, better scoring functions are needed. The CDF score seems like a great candidate, though data for experts is very hard to get. We hope that this paper will motivate the use of density scoring versus simple Brier or Log-Likelihood Scoring. Currently very few forecasters report the density and fewer keep a catalogue of it. Providing this data will allow for a better aggregation of the different forecasters, and better model building.

## References

- [1] Albuquerque Journal. https://www.abqjournal.com/857961/clinton-trump-in-tight-race-in-new-mexico.html, 2016.
- [2] A. Banerjee, X. Guo, and H. Wang. On the optimality of conditional expectation as a bregman predictor. IEEE Transactions on Information Theory, 51(7):2664–2669, 2005.
- [3] A. Banerjee, S. Merugu, I. S. Dhillon, and J. Ghosh. Clustering with bregman divergences. Journal of machine learning research, 6(Oct):1705–1749, 2005.
- [4] J. Berg, R. Forsythe, F. Nelson, and T. Rietz. Results from a dozen years of election futures markets research. Handbook of experimental economics results, 1:742–751, 2008.
- [5] P. Hummel and D. Rothschild. Fundamental models for forecasting elections.
- [6] I. Karatzas and S. Shreve. Brownian motion and stochastic calculus, volume 113. Springer Science & Business Media, 2012.
- [7] D. A. Linzer. Dynamic bayesian forecasting of presidential elections in the states. Journal of the American Statistical Association, 108(501):124–134, 2013.
- [8] M. Lott and J. Stossel. Election Betting Odds. Betfair data compiled at ElectionBettimgOdds.com by Maxim Lott and John Stossel.
- [9] M. Mohri, A. Rostamizadeh, and A. Talwalkar. Foundations of Machine Learning. The MIT Press, 2012.
- [10] J. Pasek. Predicting elections: Considering tools to pool the polls. Public Opinion Quarterly, 79(2):594–619, 2015.
- [11] W. Rudin. Real and complex analysis. Tata McGraw-Hill Education, 1987.
- [12] L. J. Savage. Elicitation of personal probabilities and expectations. Journal of the American Statistical Association, 66(336):783–801, 1971.
- [13] R. Selten. Axiomatic characterization of the quadratic scoring rule. Experimental Economics, 1(1):43–62, 1998.
- [14] W. F. Sharpe. Capital asset prices: A theory of market equilibrium under conditions of risk. The journal of finance, 19(3):425–442, 1964.
- [15] N. Silver. 2016 election forecast. http://fivethirtyeight.com/features/a-users-guide-to-fivethirtyeights-2016-general-election-forecast/, 2016.
- [16] N. N. Taleb. How to Forecast an Election. ArXiv e-prints, Mar. 2017.
- [17] J. L. Treynor. Market value, time, and risk. Time, and Risk (August 8, 1961), 1961.
- [18] J. L. Treynor. Jack treynor’s’ toward a theory of market value of risky assets’. Available at SSRN 628187, 1962.

DHRUV MADEKA

# APPENDIX A. CDF SCORE IS PROPER

Consider a forecaster, whose true measure is $\mathbb{P}$ and who reports $\mathbb{Q}$. Then his expected score is:

$$
\begin{aligned}
S(\mathbb{P}, \mathbb{Q}) &amp;= \mathbb{E}^{\mathbb{P}} \left[ \int_{-\infty}^{\infty} (Q(y) - \mathbb{1}_{y \geq x})^2 dy \right] \\
&amp;= \mathbb{E}^{\mathbb{P}} \left[ \int_{-\infty}^{\infty} Q^2(y) dy \right] - 2 \int_{-\infty}^{\infty} Q(y) \mathbb{E}^{\mathbb{P}} [\mathbb{1}_{y \geq x}] dy + \int_{-\infty}^{\infty} \mathbb{E}^{\mathbb{P}} [\mathbb{1}_{y \geq x}] dy \\
&amp;= \int_{-\infty}^{\infty} Q^2(y) dy - 2 \int_{-\infty}^{\infty} Q(y) P(y) dy + \int_{-\infty}^{\infty} P(y) dy
\end{aligned}
$$

Differentiating with respect to $\mathbb{Q}$ and setting the derivative $0$, and assuming regularity conditions on the densities, we get:

$$
\begin{aligned}
\frac{\partial S(P, Q)}{\partial Q} &amp;= 2 \int_{-\infty}^{\infty} Q(y) dy - 2 \int_{-\infty}^{\infty} P(y) dy \\
\Longrightarrow \int_{-\infty}^{\infty} P(y) dy &amp;= \int_{-\infty}^{\infty} Q(y) dy \\
\Longrightarrow P(y) &amp;= Q(y) \text{ almost everywhere}
\end{aligned}
$$

Now, we consider a Cramer type of divergence function:

$$
d(P, Q) = \int_{-\infty}^{\infty} (P(y) - Q(y))^2 dy
$$

$$
\underset{Q}{\operatorname{argmax}} \mathbb{E}^{\mathbb{P}} \left[ \int_{-\infty}^{\infty} (\mathbb{P}(y) - Q(y))^2 dy \right] = \mathbb{E}^{\mathbb{P}} \left[ \mathbb{P} \right] \tag{7}
$$

which shows that the CDF score is proper.

Appendix B The Trading Score is Proper

Consider, a two date one period model. The position at time t is $(a_{t}-b_{t})$, which is bought at a price $\frac{a_{t}+b_{t}}{2}$. At time T, we settle at the realization, which gives us

$S(a_{0},T)=\mathbb{E}^{\mathbb{P}}[\text{PNL}(a_{0},T)]$ $=\mathbb{E}^{\mathbb{P}}[-\mathbbm{1}_{\omega}(a_{0}-b_{0})+\frac{a_{0}^{2}+b_{0}^{2}}{2}]$
$\implies\frac{\partial S}{\partial a_{0}}$ $=\mathbb{E}^{\mathbb{P}}[-\mathbbm{1}_{\omega}+a_{0}]$
$\implies\underset{a_{0}}{\text{argmax}}\text{PNL}(a_{0},T)$ $=\mathbb{E}^{\mathbb{P}}[\mathbbm{1}_{\omega}]$

Hence, the profit and loss of this trading score corresponds to a strictly proper scoring function. A simple induction argument proves this for N time periods. For the position take at period $T-1$, we consider maximizing the profit and loss.

$S(a_{T-1},T)=\mathbb{E}^{\mathbb{P}}[\text{PNL}(a_{T-1},T)]$ $=\mathbb{E}^{\mathbb{P}}\bigg{[}-\mathbbm{1}_{\omega}(a_{T-1}-b_{T-1})+\frac{a_{T-1}^{2}+b_{T-1}^{2}}{2}|\mathcal{F}_{T}\bigg{]}+$
$PNL(a_{0<t<T-1},T)\mathbb{E}^{\mathbb{P}}[\mathbbm{1}_{\omega}|\mathcal{F}_{T}]$
$\implies\frac{\partial S}{\partial a_{T-1}}$ $=\mathbb{E}^{\mathbb{P}}[-\mathbbm{1}_{\omega}+a_{T-1}|\mathcal{F}_{T}]$
$\implies\underset{a_{T-1}}{\text{argmax}}\text{PNL}(a_{T-1},T)$ $=\mathbb{E}^{\mathbb{P}}[\mathbbm{1}_{\omega}|\mathcal{F}_{T}]$

Now, we can do the same for $a_{T-2}$, setting $\mathbb{E}[a_{T-1}|\mathcal{F}_{T-2}]=\mathbb{E}^{\mathbb{P}}[\mathbb{E}^{\mathbb{P}}[\mathbbm{1}_{\omega}|\mathcal{F}_{T}]|\mathcal{F}_{T-2}]=\mathbb{E}^{\mathbb{P}}[\mathbbm{1}_{\omega}|\mathcal{F}_{T-2}]$, by the tower property of the conditional expectation *[9]

DHRUV MADEKA

# APPENDIX C. RESULTS OF MODELS

![img-5.jpeg](img-5.jpeg)
FIGURE 5. In the overall Brier we see that the Online Model performed better than all the bullish models.

![img-6.jpeg](img-6.jpeg)
FIGURE 6. The CAPM Model did better than all models except the FiveThirtyEight Polls Plus Model.

ELECTION METHODOLOGIES

![img-7.jpeg](img-7.jpeg)
FIGURE 7. The CAPM Model correctly predicted OH, FL, IA, NC from very early on, which allowed better scores than FiveThirtyEight when weighted by EV, making it the best EV weighted model.

![img-8.jpeg](img-8.jpeg)
FIGURE 8. Princeton Election Consortium and HuffPost were heavily penalized for reporting probabilities close to  $100\%$ , due to the hypersensitivity of the log [13].

APPENDIX D. BEHAVIOUR OF DIFFERENT SCORING FUNCTIONS

DHRUV MADEKA

![img-9.jpeg](img-9.jpeg)
FIGURE 9. Daily Kos was very sure about MI, PA, WI, causing a massive loss.

![img-10.jpeg](img-10.jpeg)
FIGURE 10. EV Weighted Log Likelihood Score: Daily Kos was very sure about MI, PA, WI, causing a massive loss.

APPENDIX E. SIMULATION RESULTS

ELECTION METHODOLOGIES

![img-11.jpeg](img-11.jpeg)
FIGURE 11. The DK and the PEC histograms were very narrow. Here we see the flaw of the Selten, as DK's logit model created spikes in the Histogram close to 232 that are not accounted for, giving it the lowest Selten Score

![img-12.jpeg](img-12.jpeg)
FIGURE 12. The DK and PEC histogram are very similar in terms of variance, but the methodology of DK lends itself to spikes at different EV's. The Selten unduly penalizes this as there is no topology induced amongst the different bins.

DHRUV MADEKA

![img-13.jpeg](img-13.jpeg)
FIGURE 13. The DK and PEC histogram are very similar in terms of variance, but the methodology of DK lends itself to spikes at different EV's. The Selten unduly penalizes this as there is no topology induced amongst the different bins. Figure 14 shows that they are actually very similar.

![img-14.jpeg](img-14.jpeg)
FIGURE 14. The flaws of the Selten are corrected by the CDF Score, which shows that DK and PEC were very close in terms of a distributional score.

ELECTION METHODOLOGIES

![img-15.jpeg](img-15.jpeg)
FIGURE 15. Time Series of Modellers, we see that the online learning Algorithm (magenta) picks up the drop in Clinton quite quickly.

![img-16.jpeg](img-16.jpeg)
FIGURE 16. Despite being net long, the online learning algorithm (magenta) does not end up with the worst loss.

DHRUV MADEKA

![img-17.jpeg](img-17.jpeg)
FIGURE 17. As we see, the Quadratic Score has a higher profit and loss.

![img-18.jpeg](img-18.jpeg)
FIGURE 18. However, if we exclude the final result, trading with the trading score would have generated a higher P&amp;L.

ELECTION METHODOLOGIES

![img-19.jpeg](img-19.jpeg)
FIGURE 19. As we see, the Online Quadratic Model and the Online Trading Score had similar performance losing only to 538 in predicting the betting market.

DHRUV MADEKA

![img-20.jpeg](img-20.jpeg)
FIGURE 20. Plot of the different scoring functions with the x-axis representing the realization and the y-axis representing the Score. The distributions used are Gaussians with different means and standard deviations. As we see, the Selten and Spherical are flat at the tail, while the log goes parabolically to  $-\infty$ , while the CDF score goes linearly to  $-\infty$ .

ELECTION METHODOLOGIES

![img-21.jpeg](img-21.jpeg)
FIGURE 21. Each line shows the time series of probabilities for each state.

DHRUV MADEKA

![img-22.jpeg](img-22.jpeg)
FIGURE 22. Plot of the map for representing the probabilities for each state, red implies republican and blue democrat. The histogram has the number of simulations on the y axis and the Electoral Votes won on the X-axis.

ELECTION METHODOLOGIES

![img-23.jpeg](img-23.jpeg)
FIGURE 23. Here we see the samples drawn from the predictive distribution of the  $\alpha$ 's and  $\beta$ 's. We use each one to generate a noise about the state.

DHRUV MADEKA

![img-24.jpeg](img-24.jpeg)
FIGURE 24. Plot of the map for representing the probabilities for each state, red implies republican and blue democrat. The histogram has the number of simulations on the y axis and the Electoral Votes won on the X-axis. As we see the Student T distribution gives a very similar probability with fatter tails for Trump.