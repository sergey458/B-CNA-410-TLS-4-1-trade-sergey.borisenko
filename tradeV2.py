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


    def print_general_information(self):
        #print(f'timeBank: {self.botState.timeBank} ?', file=sys.stderr)
        return

    def print_market_now(self):
        #print(f'charts: {self.botState.charts}', file=sys.stderr)
        return

    def print_our_indicators(self):
        #print(f'totalPlusFromStart: {self.botState.totalPlusFromStart}', file=sys.stderr)
        return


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
        self.botState.Slast10Moves.append(current_closing_price - self.botState.charts["USDT_BTC"].closes[-2])
        if (len(self.botState.Slast10Moves) > 5):
            del self.botState.Slast10Moves[0]

        self.botState.last5Moves.append(current_closing_price)
        if (len(self.botState.last5Moves) > 5):
            del self.botState.last5Moves[0]
        for valeur in self.botState.last5Moves[1:]:
            evolution = (valeur - self.botState.last5Moves[0]) / self.botState.last5Moves[0] * 100
            somme_evolutions += evolution
        if (len(self.botState.last5Moves) > 4):
            moyenne_evolution = somme_evolutions / (len(self.botState.last5Moves) - 1)
            self.botState.moyenneEvolution = moyenne_evolution

        self.botState.last10Moves.append(self.botState.last5Moves[0])
        if (len(self.botState.last10Moves) > 5):
            del self.botState.last10Moves[0]
        for valeur in self.botState.last10Moves[1:]:
            evolution = (valeur - self.botState.last10Moves[0]) / self.botState.last10Moves[0] * 100
            somme_evolutions_10 += evolution
        if (len(self.botState.last10Moves) > 4):
            moyenne_evolution_10 = somme_evolutions_10 / (len(self.botState.last10Moves) - 1)
            self.botState.moyenneEvolution10 = moyenne_evolution_10
        

    def make_decision_buy_or_sell(self):
        dollars = self.botState.stacks["USDT"]
        BTC = self.botState.stacks["BTC"]
        current_closing_price = self.botState.charts["USDT_BTC"].closes[-1]
        affordable = dollars / current_closing_price
        buy = False
        sell = False
        #affordable = affordable


        if (self.botState.Smethod == False and dollars < 1050 and self.botState.moyenneEvolution < -2.5):
            self.botState.Fmethod = False
            return (False, True)
        else:
            sell = False
        if (self.botState.Smethod == False and dollars < 1050 and len(self.botState.last5Moves) >= 5 and len(self.botState.last10Moves) >= 5 and self.botState.moyenneEvolution10 < 0.5 and self.botState.moyenneEvolution > 2.5):
            self.botState.Fmethod = True
            return (True, False)
        else:
            buy = False


        if (self.botState.Fmethod == False and len(self.botState.Slast10Moves) == 5 and self.botState.Slast10Moves[4] < 0 and sum(self.botState.Slast10Moves[0:4]) > 0):
            if (abs(self.botState.Slast10Moves[4]) / sum(self.botState.Slast10Moves[0:4]) >= 0.2 and BTC != 0):
                self.botState.Smethod = False
                return (False, True)
            else:
                sell = False
        else:
            sell = False
        if (self.botState.Fmethod == False and len(self.botState.Slast10Moves) == 5 and sum(self.botState.Slast10Moves[0:5]) < 0 and BTC != 0):
            self.botState.Smethod = False
            return (False, True)
        else:
            sell = False

        if (self.botState.Fmethod == False and len(self.botState.Slast10Moves) == 5 and self.botState.Slast10Moves[4] > 0 and sum(self.botState.Slast10Moves[0:4]) > 0):
            if (5.0 > self.botState.Slast10Moves[4] / abs(sum(self.botState.Slast10Moves[0:4])) >= 0.8 and abs(sum(self.botState.Slast10Moves[0:4]))/current_closing_price > 0.04):
                self.botState.Smethod = True
                return (True, False)
            else:
                buy = False
        else:
            buy = False
        if (self.botState.Fmethod == False and len(self.botState.Slast10Moves) == 5 and self.botState.Slast10Moves[4] > 0 and sum(self.botState.Slast10Moves[0:4]) < 0):
            if (1.0 > self.botState.Slast10Moves[4] / abs(sum(self.botState.Slast10Moves[0:4])) >= 0.1 and abs(sum(self.botState.Slast10Moves[0:4]))/current_closing_price > 0.04):
                self.botState.Smethod = True
                return (True, False)
            else:
                buy = False
        else:
            buy = False
        return (buy, sell)



    def buy_or_sell(self, buy, sell):
        dollars = self.botState.stacks["USDT"]
        BTC = self.botState.stacks["BTC"]
        current_closing_price = self.botState.charts["USDT_BTC"].closes[-1]
        affordable = dollars / current_closing_price

        if (sell == True and BTC > 0):
            print(f'sell USDT_BTC {BTC}', flush=True)
            if (current_closing_price/self.botState.buyPrise > 1):
                self.botState.profit += 1000 * (1 + (current_closing_price/self.botState.buyPrise - 1) * 0.80) - 1000
            else:
                self.botState.profit += 1000 * (1 + (current_closing_price/self.botState.buyPrise - 1) * 0.20 + (current_closing_price/self.botState.buyPrise - 1)) - 1000
            self.botState.counterBuySell += 1
            return
        if (buy == True and dollars > 10):
            print(f'buy USDT_BTC {affordable}', flush=True)
            self.botState.buyPrise = current_closing_price
            return
        print("no_moves", flush=True)



    def parse(self, info: str):
        tmp = info.split(" ")
        if tmp[0] == "settings":
            self.botState.update_settings(tmp[1], tmp[2])
            self.print_general_information()
        if tmp[0] == "update":
            if tmp[1] == "game":
                self.botState.update_game(tmp[2], tmp[3])
        if tmp[0] == "action":
            self.print_market_now()
            #if dollars < 100:
            #    print("no_moves", flush=True)
            #else:
            #    print(f'buy USDT_BTC {0.5 * affordable}', flush=True)
            self.get_data_needed()
            self.print_our_indicators()
            (buy, sell) = self.make_decision_buy_or_sell()
            self.buy_or_sell(buy, sell)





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
        self.Slast10Moves = []
        self.averageLast10Moves10 = []
        self.last5Moves = []
        self.averageLast10Moves = []
        

        self.highest = 0
        self.lowest = 99999999999999999999
        self.moyenneEvolution = 0.0
        self.moyenneEvolution10 = 0.0
        self.buyPrise = 0.0
        self.profit = 0.0

        self.Fmethod = False
        self.Smethod = False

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
