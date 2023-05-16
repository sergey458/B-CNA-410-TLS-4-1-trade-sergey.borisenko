#!/usr/bin/python3
# -*- coding: iso-8859-1 -*
""" Python starter bot for the Crypto Trader games, from ex-Riddles.io """
__version__ = "1.0"

import sys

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
        print(f'timeBank: {self.botState.timeBank} ?', file=sys.stderr)
        print(f'maxTimeBank: {self.botState.maxTimeBank} ?', file=sys.stderr)
        print(f'timePerMove: {self.botState.timePerMove} ?', file=sys.stderr)
        print(f'candleInterval: {self.botState.candleInterval} (augmente date)', file=sys.stderr)
        print(f'candleFormat: {self.botState.candleFormat}', file=sys.stderr)
        print('date = liste de toutes les dates (augmente cheque tour)', file=sys.stderr)
        print('high = on s en fou', file=sys.stderr)
        print('low = on s en fou', file=sys.stderr)
        print('open = on s en fou', file=sys.stderr)
        print('close = prix actuel', file=sys.stderr)
        print('volume = on sen fou', file=sys.stderr)
        print(f'candlesTotal: {self.botState.candlesTotal} fin', file=sys.stderr)
        print(f'candlesGiven: {self.botState.candlesGiven} début', file=sys.stderr)
        print(f'initialStack: {self.botState.initialStack}$', file=sys.stderr)
        print(f'transactionFee: {self.botState.transactionFee}', file=sys.stderr)

    def print_market_now(self):
        print(f'##########################################################################################################################################', file=sys.stderr)
        print(f'date: {self.botState.date}', file=sys.stderr)
        print(f'stacks: {self.botState.stacks} (portefeille)', file=sys.stderr)
        print(f'charts: {self.botState.charts}', file=sys.stderr)
        # beaucoup de inutile
        ###print(f'     BTC_ETH: {self.botState.charts["BTC_ETH"].dates}', file=sys.stderr)
        #print(f'              {self.botState.charts["BTC_ETH"].highs}', file=sys.stderr)
        #print(f'              {self.botState.charts["BTC_ETH"].lows}', file=sys.stderr)
        #print(f'              {self.botState.charts["BTC_ETH"].opens}', file=sys.stderr)
        ###print(f'              {self.botState.charts["BTC_ETH"].closes}', file=sys.stderr)
        #print(f'              {self.botState.charts["BTC_ETH"].volumes}', file=sys.stderr)
        ###print(f'     USDT_ETH: {self.botState.charts["USDT_ETH"].dates}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_ETH"].highs}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_ETH"].lows}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_ETH"].opens}', file=sys.stderr)
        ###print(f'              {self.botState.charts["USDT_ETH"].closes}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_ETH"].volumes}', file=sys.stderr)
        ###print(f'     USDT_BTC: {self.botState.charts["USDT_BTC"].dates}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_BTC"].highs}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_BTC"].lows}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_BTC"].opens}', file=sys.stderr)
        ###print(f'              {self.botState.charts["USDT_BTC"].closes}', file=sys.stderr)
        #print(f'              {self.botState.charts["USDT_BTC"].volumes}', file=sys.stderr)


    def parse(self, info: str):
        tmp = info.split(" ")
        if tmp[0] == "settings":
            self.botState.update_settings(tmp[1], tmp[2])
            self.print_general_information()
        if tmp[0] == "update":
            if tmp[1] == "game":
                self.botState.update_game(tmp[2], tmp[3])
        if tmp[0] == "action":
            # This won't work every time, but it works sometimes!
            dollars = self.botState.stacks["USDT"]
            current_closing_price = self.botState.charts["USDT_BTC"].closes[-1]
            affordable = dollars / current_closing_price


            print(f'My stacks are {dollars}. The current closing price is {current_closing_price}. So I can afford {affordable}', file=sys.stderr)
            self.print_market_now()


            if dollars < 100:
                print("no_moves", flush=True)
            else:
                print(f'buy USDT_BTC {0.5 * affordable}', flush=True)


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
