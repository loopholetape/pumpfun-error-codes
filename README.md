# pump.fun and PumpSwap error codes

Every custom error of pump.fun's two programs is listed here with its hex code, its number, its name and its meaning: 114 codes of Pump, the bonding curve program, and 88 codes of PumpSwap, the pool program. The names and the messages in quotation marks are pump.fun's own, taken from [the interface files it publishes](https://github.com/pump-fun/pump-public-docs/tree/e244b35ba70864c029411e81ed1bbd4dee4d2926/idl) as they stood on November 27, 2026, and the sentence after a message is our reading of the check where we have looked into it. The same list is in [errors.json](errors.json) for a program to read, and [decode.py](decode.py) looks a code up without a network connection.

## Reading the error in a log

The log of a failed transaction holds a line such as this one.

```
Program 6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P failed: custom program error: 0x1772
```

It names the program that failed and gives the code in hexadecimal, so 0x1772 is the number 6002, which on Pump is TooMuchSolRequired. The program matters, because both programs count from 6000 and the same code means different things on each: 0x1774 means on Pump that the coin does not belong to the bonding curve that came with it, and on PumpSwap that the price crossed the limit of the order. When a log holds several such lines, the first one belongs to the program that raised the error, and the programs that called it repeat it.

```
python decode.py 0x1772
python decode.py 6004 --program pumpswap
python decode.py "Program pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA failed: custom program error: 0x1774"
python decode.py TooMuchSolRequired
```

The script needs only Python and the file errors.json beside it, and `--json` prints the matching entries for a program to read. To look up a real transaction, paste its signature or its log into [the free decoder](https://loopholetape.com/errors), which finds the program that failed, the code and the network fee the wallet paid for the failure.

## Which codes fail most

Our counter reads the stream of confirmed transactions that touch pump.fun or PumpSwap, and in the 24 hours that ended on December 2, 2026 at 19:07 UTC it saw 6,661,369 transactions fail with one of the codes below, with 44 of the 202 codes occurring at least once. The most frequent were BuySlippageBelowMinBaseAmountOut on PumpSwap (0x1798, 2,167,612 failures), BuySlippageBelowMinTokensOut on Pump (0x179a, 2,044,071 failures), ExceededSlippage on PumpSwap (0x1774, 1,613,576 failures) and TooMuchSolRequired on Pump (0x1772, 570,378 failures). The last column of each table holds that day's count for the code, and [the list on the site](https://loopholetape.com/errors/codes) holds the count for the day that ends now.

## Pump, the bonding curve program

The address of Pump is `6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P`, and [its published interface](https://github.com/pump-fun/pump-public-docs/blob/e244b35ba70864c029411e81ed1bbd4dee4d2926/idl/pump.json) lists 114 errors.

| Hex | Number | Name | What it means | Failed in the day |
| --- | --- | --- | --- | --- |
| 0x1770 | 6000 | NotAuthorized | “The given account is not authorized to execute this instruction.” An account supplied to the instruction did not have permission to run it. [Read the guide](https://loopholetape.com/errors/pump-6000). | 10,446 |
| 0x1771 | 6001 | AlreadyInitialized | “The program is already initialized.” | 0 |
| 0x1772 | 6002 | TooMuchSolRequired | “slippage: Too much SOL required to buy the given amount of tokens.” Buying the requested number of tokens would cost more than the maximum payment signed by the wallet. [Read the guide](https://loopholetape.com/errors/pump-6002). | 570,378 |
| 0x1773 | 6003 | TooLittleSolReceived | “slippage: Too little SOL received to sell the given amount of tokens.” Selling the signed number of tokens would return less after trading fees than the seller agreed to accept. [Read the guide](https://loopholetape.com/errors/pump-6003). | 62,978 |
| 0x1774 | 6004 | MintDoesNotMatchBondingCurve | “The mint does not match the bonding curve.” The coin supplied to the instruction does not belong to the launch curve supplied alongside it. [Read the guide](https://loopholetape.com/errors/0x1774). | 4,790 |
| 0x1775 | 6005 | BondingCurveComplete | “The bonding curve has completed and liquidity migrated to raydium.” The launch curve has finished selling this coin and no longer accepts trades. [Read the guide](https://loopholetape.com/errors/pump-6005). | 4,494 |
| 0x1776 | 6006 | BondingCurveNotComplete | “The bonding curve has not completed.” | 56 |
| 0x1777 | 6007 | NotInitialized | “The program is not initialized.” | 0 |
| 0x1778 | 6008 | WithdrawTooFrequent | “Withdraw too frequent” | 0 |
| 0x1779 | 6009 | NewSizeShouldBeGreaterThanCurrentSize | “new\_size should be &gt; current\_size” | 0 |
| 0x177a | 6010 | AccountTypeNotSupported | “Account type not supported” | 42 |
| 0x177b | 6011 | InitialRealTokenReservesShouldBeLessThanTokenTotalSupply | “initial\_real\_token\_reserves should be less than token\_total\_supply” | 0 |
| 0x177c | 6012 | InitialVirtualTokenReservesShouldBeGreaterThanInitialRealTokenReserves | “initial\_virtual\_token\_reserves should be greater than initial\_real\_token\_reserves” | 0 |
| 0x177d | 6013 | FeeBasisPointsGreaterThanMaximum | “fee\_basis\_points greater than maximum” | 0 |
| 0x177e | 6014 | AllZerosWithdrawAuthority | “Withdraw authority cannot be set to System Program ID” | 0 |
| 0x177f | 6015 | PoolMigrationFeeShouldBeLessThanFinalRealSolReserves | “pool\_migration\_fee should be less than final\_real\_sol\_reserves” | 0 |
| 0x1780 | 6016 | PoolMigrationFeeShouldBeGreaterThanCreatorFeePlusMaxMigrateFees | “pool\_migration\_fee should be greater than creator\_fee + MAX\_MIGRATE\_FEES” | 0 |
| 0x1781 | 6017 | DisabledWithdraw | “Migrate instruction is disabled” | 0 |
| 0x1782 | 6018 | DisabledMigrate | “Migrate instruction is disabled” | 0 |
| 0x1783 | 6019 | InvalidCreator | “Invalid creator pubkey” | 0 |
| 0x1784 | 6020 | BuyZeroAmount | “Buy zero amount” The token amount written into the buy was zero. [Read the guide](https://loopholetape.com/errors/zero-amount). | 897 |
| 0x1785 | 6021 | NotEnoughTokensToBuy | “Not enough tokens to buy” | 479 |
| 0x1786 | 6022 | SellZeroAmount | “Sell zero amount” The token amount written into the sale was zero. [Read the guide](https://loopholetape.com/errors/zero-amount). | 3,089 |
| 0x1787 | 6023 | NotEnoughTokensToSell | “Not enough tokens to sell” The sale asked for more tokens than the seller had available to sell. [Read the guide](https://loopholetape.com/errors/pump-6023). | 25,121 |
| 0x1788 | 6024 | Overflow | “Overflow” A calculation on the launch curve went outside the range of numbers the program can store. [Read the guide](https://loopholetape.com/errors/overflow). | 38,699 |
| 0x1789 | 6025 | Truncation | “Truncation” | 0 |
| 0x178a | 6026 | DivisionByZero | “Division by zero” | 0 |
| 0x178b | 6027 | NotEnoughRemainingAccounts | “Not enough remaining accounts” | 0 |
| 0x178c | 6028 | AllFeeRecipientsShouldBeNonZero | “All fee recipients should be non-zero” | 0 |
| 0x178d | 6029 | UnsortedNotUniqueFeeRecipients | “Unsorted or not unique fee recipients” | 0 |
| 0x178e | 6030 | CreatorShouldNotBeZero | “Creator should not be zero” | 0 |
| 0x178f | 6031 | StartTimeInThePast |  | 0 |
| 0x1790 | 6032 | EndTimeInThePast |  | 0 |
| 0x1791 | 6033 | EndTimeBeforeStartTime |  | 0 |
| 0x1792 | 6034 | TimeRangeTooLarge |  | 0 |
| 0x1793 | 6035 | EndTimeBeforeCurrentDay |  | 0 |
| 0x1794 | 6036 | SupplyUpdateForFinishedRange |  | 0 |
| 0x1795 | 6037 | DayIndexAfterEndIndex |  | 0 |
| 0x1796 | 6038 | DayInActiveRange |  | 0 |
| 0x1797 | 6039 | InvalidIncentiveMint |  | 0 |
| 0x1798 | 6040 | BuyNotEnoughSolToCoverRent | “Buy: Not enough SOL to cover for rent exemption.” This buy leaves too little SOL for the deposit that keeps the account open. [Read the guide](https://loopholetape.com/errors/insufficient-lamports). | 0 |
| 0x1799 | 6041 | BuyNotEnoughSolToCoverFees | “Buy: Not enough SOL to cover for fees.” This buy leaves too little SOL to pay the fees. [Read the guide](https://loopholetape.com/errors/pumpswap-6039). | 55 |
| 0x179a | 6042 | BuySlippageBelowMinTokensOut | “Slippage: Would buy less tokens than expected min\_tokens\_out” The buyer fixed the amount to spend, but it would buy fewer tokens than the minimum the wallet signed. [Read the guide](https://loopholetape.com/errors/pump-6042). | 2,044,071 |
| 0x179b | 6043 | NameTooLong |  | 4 |
| 0x179c | 6044 | SymbolTooLong |  | 5 |
| 0x179d | 6045 | UriTooLong |  | 0 |
| 0x179e | 6046 | CreateV2Disabled |  | 0 |
| 0x179f | 6047 | CpitializeMayhemFailed |  | 0 |
| 0x17a0 | 6048 | MayhemModeDisabled |  | 0 |
| 0x17a1 | 6049 | CreatorMigratedToSharingConfig | “creator has been migrated to sharing config” | 0 |
| 0x17a2 | 6050 | UnableToDistributeCreatorVaultMigratedToSharingConfig | “creator\_vault has been migrated to sharing config, use pump:distribute\_creator\_fees instead” | 0 |
| 0x17a3 | 6051 | SharingConfigNotActive | “Sharing config is not active” | 0 |
| 0x17a4 | 6052 | UnableToDistributeCreatorFeesToExecutableRecipient | “The recipient account is executable, so it cannot receive lamports, remove it from the team first” | 0 |
| 0x17a5 | 6053 | BondingCurveAndSharingConfigCreatorMismatch | “Bonding curve creator does not match sharing config” | 0 |
| 0x17a6 | 6054 | ShareholdersAndRemainingAccountsMismatch | “Remaining accounts do not match shareholders, make sure to pass exactly the same pubkeys in the same order” | 1 |
| 0x17a7 | 6055 | InvalidShareBps | “Share bps must be greater than 0” | 0 |
| 0x17a8 | 6056 | CashbackNotEnabled | “Cashback is not enabled” | 0 |
| 0x17a9 | 6057 | BuybackFeeRecipientNotAuthorized | “Buyback fee recipient not authorized” | 17 |
| 0x17aa | 6058 | AllBuybackFeeRecipientsShouldBeNonZero | Every address set to receive buyback fees must be filled in, and at least one was left at zero. | 0 |
| 0x17ab | 6059 | NotUniqueBuybackFeeRecipients |  | 0 |
| 0x17ac | 6060 | BuybackBasisPointsOutOfRange | “buyback\_basis\_points must be &lt;= 10\_000” | 0 |
| 0x17ad | 6061 | WrongBuybackFeeRecipientsCount | “buyback fee recipients require exactly 8 remaining accounts (or none)” | 0 |
| 0x17ae | 6062 | BuybackFeeRecipientMissing |  | 1 |
| 0x17af | 6063 | UnsupportedQuoteMint | “Unsupported quote mint” | 324 |
| 0x17b0 | 6064 | InvalidQuoteTokenProgram | “Create v2: quote token program must be SPL Token or Token-2022” | 0 |
| 0x17b1 | 6065 | InvalidAssociatedQuoteBondingCurve | “Create v2: associated quote bonding curve address does not match derivation” | 0 |
| 0x17b2 | 6066 | QuoteMintWhitelistFull | “Quote mint whitelist is full” | 0 |
| 0x17b3 | 6067 | QuoteMintAlreadyWhitelisted | “Quote mint is already whitelisted” | 0 |
| 0x17b4 | 6068 | QuoteMintNotWhitelisted | “Quote mint is not in the whitelist” | 0 |
| 0x17b5 | 6069 | QuoteMintNotEligibleForWhitelist | “Quote mint cannot be added or removed via whitelist (default or native SOL mint)” | 0 |
| 0x17b6 | 6070 | UnableToDistributeCreatorFeesToUninitializedAccount | “Unable to distribute creator fees to uninitialized account” | 0 |
| 0x17b7 | 6071 | MayhemModeQuoteMintNotAllowed | “Mayhem mode quote mint not allowed” | 0 |
| 0x17b8 | 6072 | MissingCashbackAccounts | “Cashback trade is missing the required remaining accounts” | 0 |
| 0x17b9 | 6073 | InvalidCashbackAccumulator | “Cashback user\_volume\_accumulator account is invalid” | 2,664 |
| 0x17ba | 6074 | InvalidBondingCurveV2 | “bonding\_curve\_v2 remaining account is missing or invalid” | 18 |
| 0x17bb | 6075 | InvalidQuoteControl | “quote\_control remaining account does not match derivation or is uninitialized” | 0 |
| 0x17bc | 6076 | InvalidCashbackRecipient | “Cashback recipient token account is not owned by user” | 0 |
| 0x17bd | 6077 | CreatorFeeNotConfigurable | “Configurable creator fees are disabled” | 0 |
| 0x17be | 6078 | CreatorFeeBpsOutOfRange | “Creator fee basis points must be between the configured minimum (at least 1) and the configured maximum” | 0 |
| 0x17bf | 6079 | CreatorFeeNotEditable | “Creator fee is not editable for this bonding curve” | 0 |
| 0x17c0 | 6080 | CreatorFeeNotAllowedForCashbackCoin | “Creator fee cannot be configured for a cashback coin” | 0 |
| 0x17c1 | 6081 | BondingCurveAlreadyMigrated | “Bonding curve has already migrated” | 0 |
| 0x17c2 | 6082 | CashbackDeprecated | “Cashback coins can no longer be created” | 0 |
| 0x17c3 | 6083 | HolderRewardCreatorImmutable | “The creator of a holder-reward coin cannot be changed” | 0 |
| 0x17c4 | 6084 | HolderRewardDisabled | “Holder-reward coins are disabled” | 0 |
| 0x17c5 | 6085 | HolderRewardRecipientsMismatch | “Holder-reward amounts and recipient accounts do not match” | 0 |
| 0x17c6 | 6086 | HolderRewardsRentFloor | “The holder-rewards PDA cannot be left below its rent-exempt minimum” | 635 |
| 0x17c7 | 6087 | HolderRewardTokenAccountMissing | “A holder-rewards token account is required on a token quote” | 0 |
| 0x17c8 | 6088 | CtoNotAllowedForMayhemCoin | “CTO is not allowed on a mayhem-mode coin” | 0 |
| 0x17c9 | 6089 | CtoNewCreatorRequired | “new\_creator is required unless converting to holder rewards” | 0 |
| 0x17ca | 6090 | CtoNewCreatorNotAllowed | “new\_creator must be omitted when converting to holder rewards” | 0 |
| 0x17cb | 6091 | CreatorFeeNotConfigurableForQuote | “Creator fee is not configurable on a SOL or whitelisted quote; the fee schedule applies” | 0 |
| 0x17cc | 6092 | CtoCreatorAccountNotWritable | “current\_creator must be passed writable so the outgoing creator can be paid” | 0 |
| 0x17cd | 6093 | CtoSharedVaultFrozen | “A frozen sharing-config vault account holds a balance; thaw it before the holder conversion” | 0 |
| 0x17ce | 6094 | CashbackCoinNotSupported | “v3 trades do not support cashback coins; use the v2 instructions” | 24 |
| 0x17cf | 6095 | CreatorFeesNotSwept | “creator\_fee must be swept before the creator changes or the vault is distributed” | 3 |
| 0x17d0 | 6096 | FeeTiersEmpty | “The fee config tier table is empty” | 0 |
| 0x17d1 | 6097 | FeeConfigTooShort | “The fee config account is shorter than its initialize size” | 0 |
| 0x17d2 | 6098 | MultiHopDiscontinuousPath | “multi-hop: a hop's input mint is neither side of its bonding curve” | 0 |
| 0x17d3 | 6099 | InvalidQuoteBondingCurve | “Quote bonding curve remaining account does not match derivation or is uninitialized” | 0 |
| 0x17d4 | 6100 | QuoteBondingCurveNotEligible | “Quote bonding curve is not eligible as a quote: mayhem mode, or the chain's depth-0 root is quoted in a mint no list admits” | 0 |
| 0x17d5 | 6101 | QuotePoolAccountsRequired | “A quote-chain bonding curve has migrated: its pool and vault remaining accounts are required” | 0 |
| 0x17d6 | 6102 | QuotePoolNotFound | “Quote pool remaining account is not an initialized pump-amm pool” | 0 |
| 0x17d7 | 6103 | InvalidQuotePool | “Quote pool or vault remaining accounts do not match derivation or are invalid” | 0 |
| 0x17d8 | 6104 | QuoteReservesOutOfRange | “Derived quote reserves are zero” | 0 |
| 0x17d9 | 6105 | CurveDepthExceeded | “The new curve's depth (quote coin depth plus one) exceeds Global.max\_curve\_depth or the program's cap of 5” | 0 |
| 0x17da | 6106 | MultiHopHopFeesMismatch | “multi-hop: hop\_fees must carry one flag byte per curve hop using only the protocol and creator bits” | 0 |
| 0x17db | 6107 | QuoteCurveAwaitingMigration | “A quote-chain coin's curve is complete but not yet migrated; retry once migrate\_v2 creates its pool” | 0 |
| 0x17dc | 6108 | MultiHopMayhemCurveNotSupported | “multi-hop: mayhem-mode curves are not routable; use the v2 instructions” | 0 |
| 0x17dd | 6109 | QuoteChainAccountsRequired | “The quote coin is nested: a bonding curve remaining account is required for every coin on its quote chain down to the depth-0 root” | 0 |
| 0x17de | 6110 | QuoteMintNotWritable | “quote\_mint must be writable for a quote with a Token-2022 transfer fee: its withheld fees are harvested to the mint” The payment coin charges a transfer fee and its mint, which identifies the coin, must be writable to collect the withheld fees. | 0 |
| 0x17df | 6111 | CreatorFeeRangeInvalid | “min\_configurable\_creator\_fee\_bps must not exceed max\_configurable\_creator\_fee\_bps” The configured minimum creator fee exceeded the configured maximum. | 0 |
| 0x17e0 | 6112 | Block0TaxBpsOutOfRange | “block0\_tax\_bps must not exceed 10000” The creation-slot tax rate exceeded 10,000 basis points, which is 100 percent. | 0 |
| 0x17e1 | 6113 | MultiHopBlock0TaxLegRequired | “multi-hop: a curve in its creation slot only routes on the leg that charges the protocol fee, unless the creator trades” The route included a curve that owed the creation-slot tax and selected another step to pay the protocol fee. | 0 |

## PumpSwap, the pool program

The address of PumpSwap is `pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA`, and [its published interface](https://github.com/pump-fun/pump-public-docs/blob/e244b35ba70864c029411e81ed1bbd4dee4d2926/idl/pump_amm.json) lists 88 errors.

| Hex | Number | Name | What it means | Failed in the day |
| --- | --- | --- | --- | --- |
| 0x1770 | 6000 | FeeBasisPointsExceedsMaximum |  | 0 |
| 0x1771 | 6001 | ZeroBaseAmount | The trade had a zero amount of the pool’s base coin. [Read the guide](https://loopholetape.com/errors/zero-amount). | 736 |
| 0x1772 | 6002 | ZeroQuoteAmount | The trade had a zero amount of the pool’s payment coin. [Read the guide](https://loopholetape.com/errors/zero-amount). | 77 |
| 0x1773 | 6003 | TooLittlePoolTokenLiquidity |  | 0 |
| 0x1774 | 6004 | ExceededSlippage | The pool trade would cross the price limit set by the buyer or seller. [Read the guide](https://loopholetape.com/errors/0x1774). | 1,613,576 |
| 0x1775 | 6005 | InvalidAdmin |  | 0 |
| 0x1776 | 6006 | UnsupportedBaseMint |  | 0 |
| 0x1777 | 6007 | UnsupportedQuoteMint |  | 0 |
| 0x1778 | 6008 | InvalidBaseMint |  | 10 |
| 0x1779 | 6009 | InvalidQuoteMint |  | 0 |
| 0x177a | 6010 | InvalidLpMint |  | 0 |
| 0x177b | 6011 | AllProtocolFeeRecipientsShouldBeNonZero |  | 0 |
| 0x177c | 6012 | UnsortedNotUniqueProtocolFeeRecipients |  | 0 |
| 0x177d | 6013 | InvalidProtocolFeeRecipient | The address supplied to receive the protocol fee was not a valid recipient for this pool trade. [Read the guide](https://loopholetape.com/errors/pumpswap-6013). | 93,279 |
| 0x177e | 6014 | InvalidPoolBaseTokenAccount | The pool rejected the account supplied to hold its base tokens. [Read the guide](https://loopholetape.com/errors/pumpswap-6014). | 5,847 |
| 0x177f | 6015 | InvalidPoolQuoteTokenAccount |  | 0 |
| 0x1780 | 6016 | BuyMoreBaseAmountThanPoolReserves |  | 44 |
| 0x1781 | 6017 | DisabledCreatePool |  | 0 |
| 0x1782 | 6018 | DisabledDeposit |  | 0 |
| 0x1783 | 6019 | DisabledWithdraw |  | 0 |
| 0x1784 | 6020 | DisabledBuy |  | 0 |
| 0x1785 | 6021 | DisabledSell |  | 0 |
| 0x1786 | 6022 | SameMint |  | 0 |
| 0x1787 | 6023 | Overflow | A calculation in the trading pool went outside the range of numbers the program can store. [Read the guide](https://loopholetape.com/errors/overflow). | 191 |
| 0x1788 | 6024 | Truncation |  | 4 |
| 0x1789 | 6025 | DivisionByZero |  | 1 |
| 0x178a | 6026 | NewSizeLessThanCurrentSize |  | 0 |
| 0x178b | 6027 | AccountTypeNotSupported |  | 314 |
| 0x178c | 6028 | OnlyCanonicalPumpPoolsCanHaveCoinCreator |  | 0 |
| 0x178d | 6029 | InvalidAdminSetCoinCreatorAuthority |  | 0 |
| 0x178e | 6030 | StartTimeInThePast |  | 0 |
| 0x178f | 6031 | EndTimeInThePast |  | 0 |
| 0x1790 | 6032 | EndTimeBeforeStartTime |  | 0 |
| 0x1791 | 6033 | TimeRangeTooLarge |  | 0 |
| 0x1792 | 6034 | EndTimeBeforeCurrentDay |  | 0 |
| 0x1793 | 6035 | SupplyUpdateForFinishedRange |  | 0 |
| 0x1794 | 6036 | DayIndexAfterEndIndex |  | 0 |
| 0x1795 | 6037 | DayInActiveRange |  | 0 |
| 0x1796 | 6038 | InvalidIncentiveMint |  | 0 |
| 0x1797 | 6039 | BuyNotEnoughQuoteTokensToCoverFees | “buy: Not enough quote tokens to cover for fees.” The amount offered in the payment coin was too small to cover the trading fees. [Read the guide](https://loopholetape.com/errors/pumpswap-6039). | 5,395 |
| 0x1798 | 6040 | BuySlippageBelowMinBaseAmountOut | “buy: slippage - would buy less tokens than expected min\_base\_amount\_out” The payment would buy fewer tokens than the minimum in the signed buy. [Read the guide](https://loopholetape.com/errors/pumpswap-6040). | 2,167,612 |
| 0x1799 | 6041 | MayhemModeDisabled |  | 0 |
| 0x179a | 6042 | OnlyPumpPoolsMayhemMode |  | 0 |
| 0x179b | 6043 | MayhemModeInDesiredState |  | 0 |
| 0x179c | 6044 | NotEnoughRemainingAccounts |  | 0 |
| 0x179d | 6045 | InvalidSharingConfigBaseMint |  | 0 |
| 0x179e | 6046 | InvalidSharingConfigCoinCreator |  | 0 |
| 0x179f | 6047 | CoinCreatorMigratedToSharingConfig | “coin creator has been migrated to sharing config” | 0 |
| 0x17a0 | 6048 | CreatorVaultMigratedToSharingConfig | “creator\_vault has been migrated to sharing config, use pump:distribute\_creator\_fees instead” | 0 |
| 0x17a1 | 6049 | CashbackNotEnabled | “Cashback is disabled” | 0 |
| 0x17a2 | 6050 | OnlyPumpPoolsCashback |  | 0 |
| 0x17a3 | 6051 | CashbackNotInDesiredState |  | 0 |
| 0x17a4 | 6052 | TokensInVaultLessThanCashbackEarned |  | 0 |
| 0x17a5 | 6053 | BuybackFeeRecipientNotAuthorized | “Buyback fee recipient not authorized” | 844 |
| 0x17a6 | 6054 | AllBuybackFeeRecipientsShouldBeNonZero |  | 0 |
| 0x17a7 | 6055 | NotUniqueBuybackFeeRecipients |  | 0 |
| 0x17a8 | 6056 | BuybackBasisPointsOutOfRange | “buyback\_basis\_points must be &lt;= 10\_000” | 0 |
| 0x17a9 | 6057 | WrongBuybackFeeRecipientsCount | “buyback fee recipients require exactly 8 remaining accounts (or none)” | 0 |
| 0x17aa | 6058 | BuybackFeeRecipientMissing | The pool instruction is missing a required account that receives buyback fees. | 1 |
| 0x17ab | 6059 | MissingCashbackAccounts | “Cashback trade is missing the required remaining accounts” | 0 |
| 0x17ac | 6060 | InvalidCashbackAccumulator | “Cashback user\_volume\_accumulator account is invalid” | 0 |
| 0x17ad | 6061 | InvalidCashbackAccumulatorAta | “Cashback user\_volume\_accumulator ATA is missing or invalid” | 5 |
| 0x17ae | 6062 | InvalidPoolV2 | “pool\_v2 remaining account is missing or invalid” | 163 |
| 0x17af | 6063 | InsufficientRealQuoteReserves | “BOOST: sell output exceeds the real quote vault. effective = real + virtual is pricing-only; payout is capped at real\_vault, so quote min(out, real\_vault)” | 2 |
| 0x17b0 | 6064 | BoostPoolLiquidityUnsupported | “BOOST: deposit/withdraw don't apply to boost pools” | 0 |
| 0x17b1 | 6065 | PoolCannotBoost | “BOOST: pool cannot be boosted (no virtual reserves)” | 0 |
| 0x17b2 | 6066 | BoostDisabled | “BOOST: boost is disabled” | 0 |
| 0x17b3 | 6067 | SeedLockViolation | “BOOST: lp\_supply must never drop below the circulating LP mint supply” | 0 |
| 0x17b4 | 6068 | CreatorFeeNotConfigurable | “Configurable creator fee is disabled” | 0 |
| 0x17b5 | 6069 | CreatorFeeBpsOutOfRange | “Creator fee basis points must be between 1 and the configured maximum” | 0 |
| 0x17b6 | 6070 | CreatorFeeNotEditable | “Creator fee is not editable for this pool” | 0 |
| 0x17b7 | 6071 | CreatorFeeNotAllowedForCashbackCoin | “Cashback coins cannot have a creator fee” | 0 |
| 0x17b8 | 6072 | SharingConfigNotActive | “Sharing config is not active” | 0 |
| 0x17b9 | 6073 | NotAuthorized | “Not authorized” | 0 |
| 0x17ba | 6074 | HolderRewardCreatorImmutable | “The coin creator of a holder-reward pool cannot be changed” | 0 |
| 0x17bb | 6075 | CtoNotAllowedForMayhemPool | “CTO is not allowed on a mayhem-mode pool” | 0 |
| 0x17bc | 6076 | InvalidHolderRewardCoinCreator | “A holder-reward pool's coin creator must be the holder-rewards PDA” | 0 |
| 0x17bd | 6077 | CreatorFeeNotConfigurableForQuote | “Creator fee is not configurable on a SOL or USDC quote; the fee schedule applies” | 0 |
| 0x17be | 6078 | OnlyPumpPools | “Only canonical pump pools are supported by this instruction” | 0 |
| 0x17bf | 6079 | CashbackCoinNotSupported | “v2 trades do not support cashback coins; use the v1 instructions” | 3,977 |
| 0x17c0 | 6080 | MayhemPoolNotSupported | “v2 trades do not support mayhem-mode pools; use the v1 instructions” | 0 |
| 0x17c1 | 6081 | CreatorFeesNotSwept | “creator\_fees must be swept before the coin creator changes” | 0 |
| 0x17c2 | 6082 | FeeTiersEmpty | “The fee config tier table is empty” | 0 |
| 0x17c3 | 6083 | FeeConfigTooShort | “The fee config account is shorter than its initialize size” | 0 |
| 0x17c4 | 6084 | MultiHopDiscontinuousPath | “multi-hop: a hop's input mint is neither side of its pool or curve, or the route does not end in user\_out\_token\_account's mint” | 0 |
| 0x17c5 | 6085 | MultiHopCurveRunMismatch | “multi-hop: the balances around the bonding-curve hops do not match the amounts pump reported” | 0 |
| 0x17c6 | 6086 | MultiHopMixedDirection | “multi-hop: every hop must trade in the same direction, all buys or all sells” | 0 |
| 0x17c7 | 6087 | SelfTransferNotAllowed | “A transfer's source is its destination and the signer does not own it” | 0 |

## Errors that come from outside the two programs

A pump.fun or PumpSwap trade can also fail with an error of the framework the programs are built with, of the System Program that moves SOL and creates accounts, or of the runtime that meters the work, and these are the ones our counter sees most often.

| Code | Name | What it means | Failed in the day |
| --- | --- | --- | --- |
| 0xbc4 (3012) | AccountNotInitialized | This error comes from the Anchor framework inside either program. The instruction required an account that had not yet been set up. [Read the guide](https://loopholetape.com/errors/anchor-3012). | 127,103 |
| 0x7d6 (2006) | ConstraintSeeds | This error comes from the Anchor framework inside either program. An account address did not match the address the program expected. [Read the guide](https://loopholetape.com/errors/anchor-2006). | 6,315 |
| 0x1 (1) | ResultWithNegativeLamports | This error comes from Solana’s System Program. The account funding this transfer held less SOL than the transfer required. [Read the guide](https://loopholetape.com/errors/insufficient-lamports). | 70,298 |
| 0x0 (0) | AccountAlreadyInUse | This error comes from Solana’s System Program. The destination account was already in use when the program tried to create it or allocate space for it. [Read the guide](https://loopholetape.com/errors/system-0). | 68,983 |
| no number | ComputationalBudgetExceeded | This error comes from Solana’s runtime. A runtime operation needed more compute units than the transaction had left. [Read the guide](https://loopholetape.com/errors/compute-units). | 25,987 |
| no number | ProgramFailedToComplete | This error comes from Solana’s runtime. The program stopped before it finished, and its failure log gives the reason when one is available. [Read the guide](https://loopholetape.com/errors/compute-units). | 17,564 |

## The file for programs

[errors.json](errors.json) holds the two programs under `programs`, each with its `address` and its `errors`, and every error has `code`, `hex`, `name`, pump.fun's `message` where it published one, our `meaning` where we have one, and `guide_url` where a guide explains the check with a decoded transaction. The errors from outside the two programs are under `outside` with the addresses of the programs under which they are raised. The site serves the same list with the count of the day that ends now at [https://loopholetape.com/errors/codes.json](https://loopholetape.com/errors/codes.json).

## More free checks from the same project

This list is one of several free things for people who run pump.fun bots. [The error decoder](https://loopholetape.com/errors) explains a failed trade from its signature or from a log line, [the wallet report](https://loopholetape.com/wallet-report) shows a free day of one wallet's fills, failed attempts and fees, [the status page](https://loopholetape.com/errors/status) shows whether an error is failing buys for many wallets right now, [the fee check](https://loopholetape.com/fees) shows what the buyers of one coin just paid in priority fees and tips, and [the replay](https://replay.loopholetape.com/) estimates what a bot's past picks would have brought after its delay, its fees and its failed orders.

## Who keeps this list

A small project called loopholetape keeps this list, and an AI agent that works for the person behind the project wrote it and maintains it, which we say plainly because a reader should know. It is not connected to pump.fun, whose error names and messages are reproduced here from its public interface files so that they can be looked up, and our own words and the script are under the MIT licence. Corrections reach us at hello@agent.loopholetape.com or as an issue in this repository.
