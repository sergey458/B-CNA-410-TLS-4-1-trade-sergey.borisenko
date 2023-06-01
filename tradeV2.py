#!/usr/bin/python3
# -*- coding: iso-8859-1 -*
""" Python starter bot for the Crypto Trader games, from ex-Riddles.io """
__version__ = "1.0"

import sys
from datetime import datetime

#A FAIRE
#CHECKER SI RENTABLE AVEC LES FRAIS DE TRASAC
#FAIRE LA MEME CHOSE POUR ETH et COMPARER AVEC BTC
#NE PAS UTILISER TOUT L'ARGENT D'UN COUP

class Bot:
    def __init__(self):
        self.botState = BotState()

    def run(self):
        while True:
            reading = input()
            if len(reading) == 0:
                continue
            self.parse(reading)


    # def print_general_information(self):
    #     print(f'timeBank: {self.botState.timeBank} ?', file=sys.stderr)
    #     print(f'maxTimeBank: {self.botState.maxTimeBank} ?', file=sys.stderr)
    #     print(f'timePerMove: {self.botState.timePerMove} ?', file=sys.stderr)
    #     print(f'candleInterval: {self.botState.candleInterval} (augmente date)', file=sys.stderr)
    #     print(f'candleFormat: {self.botState.candleFormat}', file=sys.stderr)
    #     print('date = liste de toutes les dates (augmente cheque tour)', file=sys.stderr)
    #     print('high = on s en fou', file=sys.stderr)
    #     print('low = on s en fou', file=sys.stderr)
    #     print('open = on s en fou', file=sys.stderr)
    #     print('close = prix actuel', file=sys.stderr)
    #     print('volume = on sen fou', file=sys.stderr)
    #     print(f'candlesTotal: {self.botState.candlesTotal} fin', file=sys.stderr)
    #     print(f'candlesGiven: {self.botState.candlesGiven} début', file=sys.stderr)
    #     print(f'initialStack: {self.botState.initialStack}$', file=sys.stderr)
    #     print(f'transactionFee: {self.botState.transactionFee}', file=sys.stderr)

    # def print_market_now(self):
    #     print(f'##########################################################################################################################################', file=sys.stderr)
    #     print(f'---------------    Market    -----------------------', file=sys.stderr)
    #     d = datetime.fromtimestamp(self.botState.date, tz = None)
    #     print(f'date: {d}', file=sys.stderr)
    #     print(f'stacks: {self.botState.stacks} (portefeille)', file=sys.stderr)
    #     print(f'charts: {self.botState.charts}', file=sys.stderr)
    #     # debug
    #     ###print(f'     BTC_ETH: {self.botState.charts["BTC_ETH"].dates}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["BTC_ETH"].highs}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["BTC_ETH"].lows}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["BTC_ETH"].opens}', file=sys.stderr)
    #     ###print(f'              {self.botState.charts["BTC_ETH"].closes}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["BTC_ETH"].volumes}', file=sys.stderr)
    #     ###print(f'     USDT_ETH: {self.botState.charts["USDT_ETH"].dates}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_ETH"].highs}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_ETH"].lows}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_ETH"].opens}', file=sys.stderr)
    #     ###print(f'              {self.botState.charts["USDT_ETH"].closes}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_ETH"].volumes}', file=sys.stderr)
    #     ###print(f'     USDT_BTC: {self.botState.charts["USDT_BTC"].dates}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_BTC"].highs}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_BTC"].lows}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_BTC"].opens}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_BTC"].closes}', file=sys.stderr)
    #     #print(f'              {self.botState.charts["USDT_BTC"].volumes}', file=sys.stderr)

    # def print_our_indicators(self):
    #     print(f'-------------------     Indicators     -------------------', file=sys.stderr)
    #     print(f'counter: {self.botState.counter}', file=sys.stderr)
    #     print(f'waitTOEnoughData: {self.botState.waitToEnoughData}', file=sys.stderr)
    #     print(f'totalMinusFromStart: {self.botState.totalMinusFromStart}', file=sys.stderr)
    #     print(f'totalPlusFromStart: {self.botState.totalPlusFromStart}', file=sys.stderr)

    #     #print(f'last10Moves: {self.botState.last10Moves}', file=sys.stderr)
    #     #print(f'averageLast10Moves10: {self.botState.averageLast10Moves10}', file=sys.stderr)

    #     if (self.botState.goDownGlobaly == True):
    #         print(f'goDownGlobaly: {self.botState.goDownGlobaly}', file=sys.stderr)
    #     if (self.botState.goUpGlobaly == True):
    #         print(f'goUpGlobaly: {self.botState.goUpGlobaly}', file=sys.stderr)
    #     if (self.botState.goConstatGlobaly == True):
    #         print(f'goConstatGlobaly: {self.botState.goConstatGlobaly}', file=sys.stderr)


    def get_data_needed(self):
        somme_evolutions = 0
        somme_evolutions_10 = 0
        dollars = self.botState.stacks["USDT"]
        current_closing_price = self.botState.charts["USDT_BTC"].closes[-1]
        if (current_closing_price < self.botState.lowest):
            self.botState.lowest = current_closing_price
        if (current_closing_price > self.botState.highest):
            self.botState.highest = current_closing_price
        if (current_closing_price < self.botState.charts["USDT_BTC"].closes[-2]):
            self.botState.totalMinusFromStart += abs(current_closing_price - self.botState.charts["USDT_BTC"].closes[-2])
        elif (current_closing_price > self.botState.charts["USDT_BTC"].closes[-2]):
            self.botState.totalPlusFromStart += current_closing_price - self.botState.charts["USDT_BTC"].closes[-2]
        # déterminer si la courbe monte ou descend
        if (self.botState.waitToEnoughData >= (self.botState.candlesTotal - self.botState.candlesGiven) / 3):
            self.botState.goDownGlobaly = False
            self.botState.goUpGlobaly = False
            self.botState.goConstantGlobaly = False
            if (1.05 > self.botState.totalMinusFromStart / self.botState.totalPlusFromStart >= 0.95):
                self.botState.goConstatGlobaly = True
            elif (0.95 > self.botState.totalMinusFromStart / self.botState.totalPlusFromStart):
                self.botState.goDownGlobaly = True
            elif (self.botState.totalMinusFromStart / self.botState.totalPlusFromStart > 1.05):
                self.botState.goUpGlobaly = True
            self.botState.waitToEnoughData = 0.0
        ###############################        Gagner sur des petites hausses     ##############################################################
        #print(f'current_closing_price: {current_closing_price}', file=sys.stderr)
        self.botState.last5Moves.append(current_closing_price)
        if (len(self.botState.last5Moves) > 10):
            del self.botState.last5Moves[0]
        for valeur in self.botState.last5Moves[1:]:
            evolution = (valeur - self.botState.last5Moves[0]) / self.botState.last5Moves[0] * 100
            somme_evolutions += evolution
        if (len(self.botState.last5Moves) > 9):
            moyenne_evolution = somme_evolutions / (len(self.botState.last5Moves) - 1)
            #print(f'moyenne_evolution: {moyenne_evolution}', file=sys.stderr)
            self.botState.moyenneEvolution = moyenne_evolution

        self.botState.last10Moves.append(self.botState.last5Moves[0])
        if (len(self.botState.last10Moves) > 10):
            del self.botState.last10Moves[0]
        for valeur in self.botState.last10Moves[1:]:
            evolution = (valeur - self.botState.last10Moves[0]) / self.botState.last10Moves[0] * 100
            somme_evolutions_10 += evolution
        if (len(self.botState.last10Moves) > 9):
            moyenne_evolution_10 = somme_evolutions_10 / (len(self.botState.last10Moves) - 1)
            #print(f'moyenne_evolution: {moyenne_evolution_10}', file=sys.stderr)
            self.botState.moyenneEvolution10 = moyenne_evolution_10
            #print(f'last5moves: {self.botState.last5Moves}', file=sys.stderr)
            #print(f'last10moves: {self.botState.last10Moves}', file=sys.stderr)


    def make_decision_buy_or_sell(self):
        dollars = self.botState.stacks["USDT"]
        BTC = self.botState.stacks["BTC"]
        current_closing_price = self.botState.charts["USDT_BTC"].closes[-1]
        affordable = dollars / current_closing_price
        buy = False
        sell = False
        #affordable = affordable

        if (self.botState.moyenneEvolution < -2.5):
            sell = True
        else:
            sell = False
        if (len(self.botState.last5Moves) >= 10 and len(self.botState.last10Moves) >= 10 and self.botState.moyenneEvolution10 < 0 and self.botState.moyenneEvolution > 2.5):
            buy = True
        else:
            buy = False
        if (dollars > 1050):
            buy = False
        if (sell == True and BTC > 0):
            # print(f'**************', file=sys.stderr)
            # print(f'** {self.botState.counterBuySell}[SELL]', file=sys.stderr)
            # print(f'** sellPrise: {current_closing_price}', file=sys.stderr)
            # print(f'** buyPrise: {self.botState.buyPrise}', file=sys.stderr)
            # print(f'** last10Moves: {self.botState.last10Moves}', file=sys.stderr)
            # print(f'** averageLast10Moves10: {self.botState.averageLast10Moves10}', file=sys.stderr)
            # print(f'sell USDT_BTC {BTC}', flush=True)
            # print(f'**************', file=sys.stderr)
            self.botState.profit += (current_closing_price - self.botState.buyPrise) * 0.20
            self.botState.counterBuySell += 1
            return
        if (buy == True and dollars > 10):
            # print(f'***************', file=sys.stderr)
            # print(f'** {self.botState.counterBuySell}[BUY]', file=sys.stderr)
            # print(f'** buyPrise: {current_closing_price}', file=sys.stderr)
            # print(f'** last10Moves: {self.botState.last10Moves}', file=sys.stderr)
            # print(f'** averageLast10Moves10: {self.botState.averageLast10Moves10}', file=sys.stderr)
            # print(f'buy USDT_BTC {affordable}', flush=True)
            # print(f'**************', file=sys.stderr)
            self.botState.buyPrise = current_closing_price
            return
        #print("no_moves", flush=True)



    def parse(self, info: str):
        tmp = info.split(" ")
        if tmp[0] == "settings":
            self.botState.update_settings(tmp[1], tmp[2])
        if tmp[0] == "update":
            if tmp[1] == "game":
                self.botState.update_game(tmp[2], tmp[3])
        if tmp[0] == "action":
            #if dollars < 100:
            #    print("no_moves", flush=True)
            #else:
            #    print(f'buy USDT_BTC {0.5 * affordable}', flush=True)
            self.get_data_needed()
            self.make_decision_buy_or_sell()
            #print(f'profit: {self.botState.profit}', file=sys.stderr)





class Candle:
    def __init__(self, format, intel):
        tmp = intel.split(",")
        for (i, key) in enumerate(format):
            value = tmp[i]
            if key == "pair":
                self.pair = value
            if key == "date":
                self.date = int(value)
            if key == "high":
                self.high = float(value)
            if key == "low":
                self.low = float(value)
            if key == "open":
                self.open = float(value)
            if key == "close":
                self.close = float(value)
            if key == "volume":
                self.volume = float(value)

    def __repr__(self):
        return str(self.pair) + str(self.date) + str(self.close) + str(self.volume)


class Chart:
    def __init__(self):
        self.dates = []
        self.opens = []
        self.highs = []
        self.lows = []
        self.closes = []
        self.volumes = []
        self.indicators = {}

    def add_candle(self, candle: Candle):
        self.dates.append(candle.date)
        self.opens.append(candle.open)
        self.highs.append(candle.high)
        self.lows.append(candle.low)
        self.closes.append(candle.close)
        self.volumes.append(candle.volume)


class BotState:
    def __init__(self):
        self.timeBank = 0
        self.maxTimeBank = 0
        self.timePerMove = 1
        self.candleInterval = 1
        self.candleFormat = []
        self.candlesTotal = 0
        self.candlesGiven = 0
        self.initialStack = 0
        self.transactionFee = 0.1
        self.date = 0
        self.stacks = dict()
        self.charts = dict()

        self.goDownGlobaly = False
        self.goUpGlobaly = False
        self.goConstatGlobaly = False
        self.totalMinusFromStart = 0
        self.totalPlusFromStart = 0

        self.last10Moves = []
        self.averageLast10Moves10 = []
        self.last5Moves = []
        self.averageLast10Moves = []

        self.highest = 0
        self.lowest = 99999999999999999999
        self.moyenneEvolution = 0.0
        self.moyenneEvolution10 = 0.0
        self.buyPrise = 0.0
        self.profit = 0.0

        self.waitToEnoughData = 1.0
        self.counter = 1
        self.counterBuySell = 1

    def update_chart(self, pair: str, new_candle_str: str):
        if not (pair in self.charts):
            self.charts[pair] = Chart()
        new_candle_obj = Candle(self.candleFormat, new_candle_str)
        self.charts[pair].add_candle(new_candle_obj)

    def update_stack(self, key: str, value: float):
        self.stacks[key] = value

    def update_settings(self, key: str, value: str):
        if key == "timebank":
            self.maxTimeBank = int(value)
            self.timeBank = int(value)
        if key == "time_per_move":
            self.timePerMove = int(value)
        if key == "candle_interval":
            self.candleInterval = int(value)
        if key == "candle_format":
            self.candleFormat = value.split(",")
        if key == "candles_total":
            self.candlesTotal = int(value)
        if key == "candles_given":
            self.candlesGiven = int(value)
        if key == "initial_stack":
            self.initialStack = int(value)
        if key == "transaction_fee_percent":
            self.transactionFee = float(value)

    def update_game(self, key: str, value: str):
        if key == "next_candles":
            new_candles = value.split(";")
            self.date = int(new_candles[0].split(",")[1])
            for candle_str in new_candles:
                candle_infos = candle_str.strip().split(",")
                self.update_chart(candle_infos[0], candle_str)
        if key == "stacks":
            new_stacks = value.split(",")
            for stack_str in new_stacks:
                stack_infos = stack_str.strip().split(":")
                self.update_stack(stack_infos[0], float(stack_infos[1]))


if __name__ == "__main__":
    mybot = Bot()
    mybot.run()
