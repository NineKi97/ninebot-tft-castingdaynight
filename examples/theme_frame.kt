/*
 * Builds the plaintext Ninebot 5" TFT day/night theme frame.
 *
 * This only builds the 11-byte plaintext frame. It does NOT perform BLE
 * connection, Ninebot V2 authentication or frame encryption; feed the result
 * into your own authenticated session layer.
 */
object NinebotTftThemeFrame {
    private const val BOARD_TFT = 0x23
    private const val CMD_THEME = 0x06
    private const val REG_THEME = 0xF7

    /** Night = light text, day = dark text. */
    fun build(night: Boolean): ByteArray {
        val payload = byteArrayOf(0x01, 0x00, if (night) 0x01 else 0x00, 0x00)
        return byteArrayOf(
            0x5A,
            0xA5.toByte(),
            payload.size.toByte(),
            0x3E,
            BOARD_TFT.toByte(),
            CMD_THEME.toByte(),
            REG_THEME.toByte()
        ) + payload
    }
}
