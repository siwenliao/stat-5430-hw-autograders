library(testthat)

# Question 1: T-Test

test_that("doTTest returns correct class and list (visible)", {

  result <- doTTest(c(1, 2, 3, 4, 5))

  expect_true(inherits(result, "TwoSidedTTest"))
  expect_true(is.list(result))
  expect_true(all(c("decision", "testStat") %in% names(result)))
})


test_that("doTTest computes correct test statistic (visible)", {

  x <- c(1, 2, 3, 4, 5)
  expected <- mean(x) / (sd(x) / sqrt(length(x)))

  expect_equal(doTTest(x)$testStat, expected)
})


test_that("doTTest makes correct decisions", {

  expect_equal(
    doTTest(c(1, 2, 3, 4, 5))$decision,
    "reject"
  )

  expect_equal(
    doTTest(c(-2, -1, 0, 1, 2))$decision,
    "fail to reject"
  )

  expect_equal(
    doTTest(c(-1, -2, -3, -4, -5))$decision,
    "reject"
  )
})


test_that("doTTest handles significance levels correctly", {

  x <- c(1, 2, 3, 4, 5)

  expect_equal(doTTest(x), doTTest(x, 0.05))

  expect_true(
    doTTest(x, 0.01)$decision == "fail to reject" &&
      doTTest(x, 0.10)$decision == "reject"
  )
})


test_that("check TwoSidedTTest summary method (visible)", {

  expect_true(is.function(summary.TwoSidedTTest))
})


# Question 2: Importance Sampling

test_that("check ImpSamp is an R6 class (visible)", {

  expect_true(inherits(ImpSamp, "R6ClassGenerator"))
})


test_that("ImpSamp initializes functions correctly (visible)", {

  f <- function(x) -x^2 / 2
  q <- function(n) rnorm(n)
  logq <- function(x) dnorm(x, log = TRUE)

  obj <- ImpSamp$new(
    logFEvalFunc = f,
    qSampFunc = q,
    logQEvalFunc = logq
  )

  expect_true(inherits(obj, "ImpSamp"))

  expect_true(
    identical(obj$logFEval, f) &&
      identical(obj$qSamp, q) &&
      identical(obj$logQEval, logq)
  )
})


test_that("computeApproxExpec with equal weights (visible)", {

  obj <- ImpSamp$new(
    logFEvalFunc = function(x) rep(0, length(x)),
    qSampFunc = function(n) seq_len(n),
    logQEvalFunc = function(x) rep(0, length(x))
  )

  expect_equal(obj$computeApproxExpec(5), 3)
  expect_equal(obj$computeApproxExpec(10), 5.5)
})


test_that("computeApproxExpec with unequal weights", {

  obj <- ImpSamp$new(
    logFEvalFunc = function(x) log(x),
    qSampFunc = function(n) seq_len(n),
    logQEvalFunc = function(x) rep(0, length(x))
  )

  expect_equal(obj$computeApproxExpec(5), 55 / 15)
})


test_that("computeApproxExpec uses proposal density correctly", {

  obj <- ImpSamp$new(
    logFEvalFunc = function(x) rep(0, length(x)),
    qSampFunc = function(n) seq_len(n),
    logQEvalFunc = function(x) -log(x)
  )

  expect_equal(obj$computeApproxExpec(5), 55 / 15)
})


test_that("computeApproxExpec is numerically stable", {

  obj <- ImpSamp$new(
    logFEvalFunc = function(x) -10000 + log(x),
    qSampFunc = function(n) seq_len(n),
    logQEvalFunc = function(x) rep(0, length(x))
  )

  result <- obj$computeApproxExpec(5)

  expect_true(is.finite(result))
  expect_equal(result, 55 / 15, tolerance = 1e-8)
})