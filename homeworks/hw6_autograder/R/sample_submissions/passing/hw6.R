
### Question 1: Kronecker Products and The "vec" Operator  ---------------------
# If you are dealing with random matrices, you might need to vectorize a
# matrix object. This is not the same as "vectorization" in programming.
# Instead, it means you write the matrix as a big column vector by stacking
# the columns on top of each other. Specifically, if you have a n x p
# real-valued matrix X, then
#                | X_1 |
#       vec(X) = |  :  |
#                | X_p |
# where X_i is the ith column as an n x 1 column vector. There is another
# operator that we will use, the Kronecker product:
#                 | a_11 B   ...   a_1n B |
#       A (x) B = |   :       .      :    |
#                 | a_m1 B   ...   a_mn B |
# If A is m x n and B is p x q, then A (x) B is pm x qn.
# (Notation: "(x)" = Kronecker product, written %x% in R.)


# Question 1a ------------------------------------------------------------------
# Write a function called vec(myMatrix). Its input should be one matrix object.
# It’s output should be a vector. Hint: matrix objects are stored in 
# column-major order.

vec <- function(myMatrix) {
  # Matrices are stored column-major, so dropping the dim attribute
  # stacks the columns on top of each other.
  return(as.vector(myMatrix))
}

# Question 1b ------------------------------------------------------------------
# Write a function called unVec(myVector, nRows) that takes in the vectorized
# matrix as a vector, splits that into elements with nRows elements, and then 
# places them together shoulder-to-shoulder as a matrix.

unVec <- function(myVector, nRows) {
  return(matrix(myVector, nrow = nRows))
}


# Question 1c ------------------------------------------------------------------
# Write a function called stackUp(m, BMat) that returns 1_m (x) B where 1_m
# is a length m column vector of ones. You may check your work with %x%,
# but do not use this in your function.

stackUp <- function(m, BMat) {
  # 1_m (x) B stacks m copies of B on top of each other.
  return(BMat[rep(seq_len(nrow(BMat)), times = m), , drop = FALSE])
}

# Question 1d ------------------------------------------------------------------
# Write a function called shoulderToShoulder(n, BMat) that returns
# 1_n^T (x) B where 1_n^T is a length n row vector of ones. You may check
# your work with %x%, but do not use this in your function.

shoulderToShoulder <- function(n, BMat) {
  # 1_n^T (x) B places n copies of B side by side.
  return(BMat[, rep(seq_len(ncol(BMat)), times = n), drop = FALSE])
}

### Question 2: Militarized Interstate Disputes --------------------------------
# This problem uses the Militarized Interstate Disputes cite
# data set from The Correlates of War Project. There are four .csv files we use 
# for this problem. MIDA 5.0.csv contains the essential attributes of each 
# militarized interstate dispute from 1/1/1816 through 12/31/2014. 
# MIDB 5.0.csv describes the participants in each of those disputes. 
# MIDI 5.0.csv contains the essential elements of each militarized interstate 
# incident, and MIDIP 5.0.csv describes the participants in each of those incidents.


# Question 2a ------------------------------------------------------------------
# Read in the four data sets and give them the names mida, midb, midi, and midp. 
# Take care to convert all instances of -9 to NA.

mida <- read.csv("MIDA 5.0.csv", na.strings = "-9", strip.white = TRUE)
midb <- read.csv("MIDB 5.0.csv", na.strings = "-9", strip.white = TRUE)
midi <- read.csv("MIDI 5.0.csv", na.strings = "-9", strip.white = TRUE)
midp <- read.csv("MIDIP 5.0.csv", na.strings = "-9", strip.white = TRUE)


# Question 2b ------------------------------------------------------------------
# Examine all rows of midb where its dispnum column equals 2.
# Do not change midb permanently. Are these two rows corresponding to the same
# conflict? If so, assign TRUE to sameConflict. Otherwise, assign FALSE.

midb[midb$dispnum == 2, ]
sameConflict <- TRUE

# Question 2c ------------------------------------------------------------------
# Join the first two data sets together on the dispute number column (dispnum).
# Call the resulting data.frame join1. Do not address any concerns about 
# duplicate columns.
join1 <- merge(mida, midb, by = "dispnum")

# Question 2d ------------------------------------------------------------------
# Is there any difference between doing an inner join and an outer join in the 
# previous question? If there was a difference, assign TRUE to theyAreNotTheSame.
# Otherwise, assign FALSE to it.
outerJoin1 <- merge(mida, midb, by = "dispnum", all = TRUE)
theyAreNotTheSame <- nrow(outerJoin1) != nrow(join1)

# Question 2e ------------------------------------------------------------------
# Join the last two data sets together by incidnum and call the result join2. 
# Is there any difference between an inner and an outer join for this problem? 
# Why or why not? Do not address any concerns about duplicate columns.

join2 <- merge(midi, midp, by = "incidnum")
outerJoin2 <- merge(midi, midp, by = "incidnum", all = TRUE)
nrow(outerJoin2) != nrow(join2)

# Yes, there is a difference. Some incidnum values appear in only one
# of the two data sets, so they have no match in the other. An inner join
# keeps only incidents found in both midi and midp and drops the unmatched
# rows. An outer join keeps every row from both data sets and fills the
# columns from the missing side with NA, so the outer join has more rows.

# Question 2f ------------------------------------------------------------------
# The codebook mentions that the last two data sets don’t go as far back in
# time as the first two. Suppose then that we only care about the events in join2.
# Merge join2 and join1 in a way where all undesired rows from join1 are discarded, 
# and all rows from join2 are kept. Call the resulting data.frame midData. Do not 
# address any concerns about duplicate columns.
join2Key <- if ("dispnum" %in% names(join2)) "dispnum" else "dispnum.x"
midData <- merge(join2, join1,
                 by.x  = c(join2Key, "ccode"),
                 by.y  = c("dispnum", "ccode"),
                 all.x = TRUE)


# Question 2g ------------------------------------------------------------------
# Use a scatterplot to display the relationship between the maximum duration and 
# the end year. Plot each country as a different color.
countries  <- factor(midData$stabb.x)
countryCol <- rainbow(nlevels(countries))

plot(midData$endyear.x.y, midData$maxdur,
     col  = countryCol[countries],
     pch  = 19,
     xlab = "End year",
     ylab = "Maximum duration (days)",
     main = "Maximum dispute duration by end year (colored by country)")

# Question 2h ------------------------------------------------------------------
# Create a data.frame called longData that has the following three columns from 
# midp: incidnum (incident identification number) stabb (state abbreviation of
# participant) and fatalpre (precise number of fatalities). Convert this to “wide”
# format. Make the new table called wideData. Use the incident number row as a 
# unique row-identifying variable.
longData <- midp[, c("incidnum", "stabb", "fatalpre")]
wideData <- reshape(longData,
                    idvar     = "incidnum",
                    timevar   = "stabb",
                    direction = "wide")
rownames(wideData) <- NULL


# Bonus Question ---------------------------------------------------------------
# Bonus Question: identify all column pairs that contain duplicate information 
# in midData, remove all but one of the columns, and change the column name back 
# to its original name.

# Original name = column name with any merge suffixes (.x / .y) stripped
originalName <- function(x) {
  gsub("(\\.(x|y))+$", "", x)
}

# 1. Identify every pair of columns holding identical information
#    (only compare columns that share the same original name)
colNames <- names(midData)
dupPairs <- data.frame(col1 = character(), col2 = character())
for (j in seq_along(colNames)[-length(colNames)]) {
  for (k in (j + 1):length(colNames)) {
    sameName <- originalName(colNames[j]) == originalName(colNames[k])
    sameData <- isTRUE(all.equal(midData[[j]], midData[[k]],
                                 check.attributes = FALSE))
    if (sameName && sameData) {
      dupPairs <- rbind(dupPairs,
                        data.frame(col1 = colNames[j], col2 = colNames[k]))
    }
  }
}
#dupPairs

# 2. Remove all but one column from each duplicate group
#    (the first column of each group is kept; later copies are dropped)
dropCols <- unique(dupPairs$col2)
midData  <- midData[, !names(midData) %in% dropCols]

# 3. Change the surviving column names back to the original name
#    (only where that name is now unique, so nothing collides)
baseNames <- originalName(names(midData))
renameOK  <- baseNames != names(midData) &
  !duplicated(baseNames) & !duplicated(baseNames, fromLast = TRUE)
names(midData)[renameOK] <- baseNames[renameOK]

#names(midData)
