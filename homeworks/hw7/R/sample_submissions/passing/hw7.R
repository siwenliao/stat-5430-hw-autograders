library(R6)

# Question 1: T-Test

doTTest <- function(dataVec, significanceLevel = 0.05) {

  n <- length(dataVec)
  xBar <- mean(dataVec)
  s <- sd(dataVec)

  testStat <- xBar / (s / sqrt(n))

  criticalValue <- qt(
    1 - significanceLevel / 2,
    df = n - 1
  )

  if (abs(testStat) > criticalValue) {
    decision <- "reject"
  } else {
    decision <- "fail to reject"
  }

  result <- list(
    decision = decision,
    testStat = testStat
  )

  class(result) <- "TwoSidedTTest"

  return(result)
}


summary.TwoSidedTTest <- function(object, ...) {

  cat("Two-sided T-test\n")
  cat("Test statistic:", object$testStat, "\n")
  cat("Decision:", object$decision, "\n")
}


# Question 2: Importance Sampling

ImpSamp <- R6Class(
  classname = "ImpSamp",

  public = list(

    qSamp = NULL,
    logQEval = NULL,
    logFEval = NULL,

    initialize = function(logFEvalFunc, qSampFunc, logQEvalFunc) {

      self$logFEval <- logFEvalFunc
      self$qSamp <- qSampFunc
      self$logQEval <- logQEvalFunc
    },

    computeApproxExpec = function(n) {

      x <- self$qSamp(n)

      logW <- self$logFEval(x) - self$logQEval(x)

      m <- max(logW)
      w <- exp(logW - m)

      w <- w / sum(w)

      return(sum(w * x))
    }
  )
)