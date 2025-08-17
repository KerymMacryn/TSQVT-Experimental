# Minimal non-Gaussianity utilities (toy).

skewness <- function(x) {
  m <- mean(x); s <- sd(x)
  mean(((x - m)/s)^3)
}

kurtosis_excess <- function(x) {
  m <- mean(x); s <- sd(x)
  mean(((x - m)/s)^4) - 3
}

bispec_proxy <- function(x) {
  n <- length(x)
  if (n < 3) return(NA)
  mean(x[1:(n-2)] * x[2:(n-1)] * x[3:n])
}
