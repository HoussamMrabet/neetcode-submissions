class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "g#<)?]kt]*DX?2b>3MH|?^6u8b8[TgFT"
        encoded = "6:Q,k9R}Cm$ZS?FC)4pzm{bg1gG0giL#".join(strs)
        return "".join(chr((ord(c) + 13) % 0x110000) for c in encoded)

    def decode(self, s: str) -> List[str]:
        if s == "g#<)?]kt]*DX?2b>3MH|?^6u8b8[TgFT":
            return []
        decoded = "".join(chr((ord(c) - 13) % 0x110000) for c in s)
        return decoded.split("6:Q,k9R}Cm$ZS?FC)4pzm{bg1gG0giL#")