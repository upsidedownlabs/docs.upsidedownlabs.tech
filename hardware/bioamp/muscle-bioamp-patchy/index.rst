.. _muscle-bioamp-patchy:

Muscle BioAmp Patchy
#####################

:bdg-danger:`v0.2`

.. Overview and Features & Specifications are on the datasheet first page of this product's PDF
   (_static/latex/muscle-bioamp-patchy.yml), so they are left out of that PDF. The website and
   other PDFs that include this page (e.g. kits) still show them.

.. raw:: latex

   \begin{udlsummary-muscle-bioamp-patchy}

Overview
**********

Muscle BioAmp Patchy is a wearable electromyography (EMG) sensor. EMG records the small electrical
signals your muscles make when you tighten them. Patchy snaps directly onto gel electrodes that stick
to your skin, so you can wear it like a patch.

Patchy has reverse polarity protection, a power indicator, and onboard snap connectors. It uses
Upside Down Labs' BioAmp sensing technology to record muscle signals precisely. You can use those
signals as input for a human-computer interface (HCI), such as a game you control by flexing a muscle.

.. figure:: media/Patchy-All-Colors.*
    :align: center
    :alt: Muscle BioAmp Patchy boards in several colors.

Features & Specifications
**************************

+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Operating Voltage     | 5 V                                                                                                                                                                                |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Input Impedance       | 10^12 ohm                                                                                                                                                                          |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Fixed Gain            | x2420                                                                                                                                                                              |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Bandpass filter       | 72 – 720 Hz                                                                                                                                                                        |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Wearable              | Yes                                                                                                                                                                                |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Compatible Hardware   | Any development board with an ADC (Arduino UNO & Nano, Adafruit QtPy, STM32 Blue Pill, BeagleBone Black, Raspberry Pi Pico, to name just a few) or a standalone ADC of your choice |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BioPotentials         | EMG (Electromyography)                                                                                                                                                             |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| No. of channels       | 1                                                                                                                                                                                  |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Electrodes            | 3 (Positive, Negative, and Reference)                                                                                                                                              |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Dimensions            | 4.7 x 1.4 cm                                                                                                                                                                       |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Open Source           | Hardware + Software                                                                                                                                                                |
+-----------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. raw:: latex

   \end{udlsummary-muscle-bioamp-patchy}

Hardware
*********

The images below show the hardware design.


.. figure:: media/PCB-Front.*
    :align: center
    :alt: Front PCB layout showing the IN+ and IN- snap mounting holes and the VCC, GND, OUT, and REF pin labels.
    :width: 60%

    PCB Front

.. figure:: media/PCB-Back.*
    :align: center
    :alt: Rear PCB layout showing the two electrode snap mounting holes and the REF, OUT, GND, and VCC pin labels.
    :width: 60%

    PCB Back

.. figure:: media/patchy-assembled-board-guide.jpg
    :align: center
    :alt: Both faces of the assembled red Patchy board, showing the electrode snaps, components, and pin header.
    :width: 60%

    Assembled PCB

Contents of the kit
********************

.. figure:: media/kit-contents.jpg
    :align: center
    :alt: One Patchy board, one cable with a four-position Patchy plug, three Arduino leads and
          a separate reference snap, six gel electrodes, and four alcohol swabs.

We have made a complete unboxing video of the kit. Please find the link below: 

.. youtube:: qRKU_HvapDE
    :align: center
    :width: 100%

Software requirements
**********************

1. **Arduino IDE**
   
   - Latest Version (v2.3.8+): `Arduino IDE Latest Version Download <https://www.arduino.cc/en/software>`_ `(Recommended for faster compilation and enhanced support for the latest Arduino UNO Development Boards)`
   
   - Legacy Version (v1.8.19): `Arduino IDE v1.8.19 (legacy IDE) Download <https://www.arduino.cc/en/software>`_  `(For Real-time signal visualization using a better built-in Serial Plotter)`

.. tip:: Use Arduino IDE 2.3.8 or newer to upload your sketch in Step 6. To follow the built-in Serial
   Plotter walkthrough in Step 7, switch to Arduino IDE 1.8.19. The walkthrough uses the older plotter,
   so the menus and controls shown there match that version.

.. figure:: ../../../kits/diy-neuroscience/basic/media/arduino-ide.*
    :align: center
    :alt: Arduino IDE v1.8.19 (legacy IDE)

2. **Chords Web Visualizer**
   
   Use `Chords Web <https://chords.upsidedownlabs.tech>`_ to visualize biopotential signals in your browser. To use it, upload `Chords Arduino Firmware <https://github.com/upsidedownlabs/chords-arduino-firmware>`_ in Step 6 instead of the Arduino Serial Plotter examples.
   
   .. figure:: ../../../software/chords/chords-web/media/chords_landing_page.*
    :align: center
    :alt: Chords Web Landing Page

    Chords Web Landing Page

   .. note:: For detailed instructions and visualization tips, check the :ref:`Chords Web Documentation <chords>`.

    .. youtube:: IVIPnk9z75g
        :align: center
        :width: 90%

Using the kit
****************

.. warning:: Unplug the laptop charger and disconnect any mains-powered peripherals from
   the setup before connecting Arduino USB or placing any electrodes on your skin. Keep
   the laptop on battery while recording. Complete wiring, USB connections, and uploads
   with all pads off your body. Remove all three pads before changing wiring, connecting
   or disconnecting USB, or uploading again. Remove the pads and disconnect Arduino USB
   before reconnecting the charger or mains-powered peripherals.

Step 1: Connect reference cable
=================================

1. Orient the **supplied cable plug** to match the labels printed on the Patchy board.
   On the supplied four-wire cable shown here, red connects to ``VCC``, black to ``GND``,
   yellow to ``OUT``, and white (the reference snap lead) to ``REF``.

   .. figure:: media/ref-cable-connection.jpg
       :figclass: compact-photo
       :align: center
       :alt: Patchy board and cable connector held next to each other, with the connector facing the board pin header.

       Orient the plug before fitting it to the board.

2. Push the plug onto the header so all four pins are engaged. The white wire ends in the loose
   snap for the reference electrode.

   .. only:: html

       .. figure:: media/patchy-electrode-connection.webp
           :align: center
           :alt: Supplied cable plugged into the Patchy header at VCC, GND, OUT, and REF, with the separate reference snap visible.

           Cable fully seated, with the separate reference snap ready for its gel electrode.

   .. only:: not html

       .. figure:: media/patchy-electrode-connection.jpg
           :figclass: compact-photo
           :align: center
           :alt: Supplied cable plugged into the Patchy header at VCC, GND, OUT, and REF, with the separate reference snap visible.

           Cable fully seated, with the separate reference snap ready for its gel electrode.

Step 2: Connecting sensor to gel electrodes
================================================

1. Snap one gel electrode onto the sensor's ``IN+`` connector and a second gel electrode onto its ``IN-`` connector.
2. Snap a third gel electrode onto the loose reference snap at the end of the white
   ``REF`` lead. Leave the backing on all three pads until Step 7.

.. list-table:: Electrode connections (schematic, independent of board orientation)
   :header-rows: 1

   * - Connection on Patchy
     - Where the gel pad snaps on
   * - ``IN+`` and ``IN-``
     - Two snaps on the board, one pad per snap
   * - ``REF`` via the white wire
     - One separate snap at the end of the cable, one pad

Step 3: Skin Preparation
=============================

Apply Nuprep Skin Preparation Gel on the skin surface where electrodes would be placed to remove dead skin cells and clean the skin from dirt. After rubbing the skin surface thoroughly, clean it with an alcohol wipe or a wet wipe.

For more information, please check out detailed step by step :ref:`skin-preparation`.

Step 4: Check the electrode placement
=======================================

Use this step to find where the pads will go. Keep all three pads off your skin until
the wiring and upload are complete in Steps 5 and 6.

Use the photo below to check the placement: the two pads on the board sit over the forearm muscle,
and the pad on the loose reference snap sits at the elbow. The photo uses a separate red reference
lead. With the supplied cable from Step 1, use the white ``REF`` lead instead.

This setup records surface EMG from forearm muscles. To record from another muscle, place ``IN+`` and
``IN-`` over that muscle and place ``REF`` on a bony area.

.. only:: html

    .. figure:: media/patchy-on-hand.webp
        :align: center
        :alt: Patchy attached to two gel electrodes over the forearm, with a separate reference electrode on the bony part of the elbow.

        Forearm electrode placement with the reference on the elbow.

.. only:: not html

    .. figure:: media/patchy-on-hand.jpg
        :align: center
        :alt: Patchy attached to two gel electrodes over the forearm, with a separate reference electrode on the bony part of the elbow.

        Forearm electrode placement with the reference on the elbow.

Step 5: Connect Arduino UNO R3
=================================

With USB unplugged and all pads off your skin, look for these labels on the Arduino UNO R3.
Connect the three wires shown in the wiring diagram:

- **Red**, from Patchy ``VCC``: Arduino ``5V``.
- **Black**, from Patchy ``GND``: Arduino ``GND``.
- **Yellow**, from Patchy ``OUT``: Arduino analog pin ``A0``.

Use the supplied jumper cables. The white wire goes to the reference electrode, not to the Arduino.
If you connect ``OUT`` to a different analog input, select the matching channel in Chords Web
or change ``INPUT_PIN`` in the Serial Plotter sketch.

.. figure:: media/pathcy-arduino-connections.*
    :align: center
    :alt: Wiring diagram showing Patchy VCC to Arduino Uno 5V, GND to GND, and OUT to A0, with the reference electrode at the elbow.

    Connections with Arduino UNO R3

.. note:: This wiring example is for an Arduino UNO R3. If you use a different board or an analog-to-digital converter (ADC), check its pin labels and voltage limits before copying these connections.

Step 6: Upload the code
===========================

.. warning:: Keep all pads off your skin while connecting Arduino USB, checking the port,
   and uploading. Confirm the laptop is running on battery with the charger and
   mains-powered peripherals disconnected before connecting Arduino USB.

- Connect your **Arduino UNO R3** to your laptop using the USB cable.

- Choose the sketch for the viewer you want to use, then open it in Arduino IDE 2.3.8 or newer.

  - **Chords Web:** For the Arduino UNO R3 shown in Step 5, use the
    `Chords sketch for Arduino UNO R3 <https://github.com/upsidedownlabs/Chords-Arduino-Firmware/blob/main/AVR-NANO-UNO-MEGA/AVR-NANO-UNO-MEGA.ino>`_.
    Near the top of the sketch, remove the leading ``//`` from ``#define BOARD_UNO_R3``.
    Leave all the other board choices commented out.
    For a different board, find its sketch in the
    `Chords Arduino Firmware supported boards table <https://github.com/upsidedownlabs/Chords-Arduino-Firmware#supported-boards>`_.
  - **Arduino Serial Plotter:** Choose one of the two EMG sketches below.

    - :fab:`github;pst-color-primary`
      `EMG Filter <https://github.com/upsidedownlabs/Muscle-BioAmp-Arduino-Firmware/blob/main/02_EMG_Filter/02_EMG_Filter.ino>`_
      shows the filtered EMG waveform.
    - :fab:`github;pst-color-primary`
      `EMG Envelope <https://github.com/upsidedownlabs/Muscle-BioAmp-Arduino-Firmware/blob/main/03_EMG_Envelope/03_EMG_Envelope.ino>`_
      shows a filtered waveform and a smoother trace of its amplitude as you flex and relax.

- Go to ``Tools`` > ``Board`` and select **Arduino Uno** for the UNO R3. If you're using
  another board, select its matching entry.
- In ``Tools`` > ``Port``, select the serial port for your board.
- **Tip:** If several ports are listed, unplug Arduino USB and note which entry disappears.
  With the laptop still on battery and the pads off your skin, reconnect Arduino USB and
  select the port that reappears.
- ``Upload`` the code.

.. tip:: For better signal acquisition, stay at least 5 meters from AC-powered appliances. See :ref:`Tips for better signal acquisition <tips-for-best-signal-acquisition>`.

Step 7: Visualizing the EMG signals
======================================

Once the upload finishes, leave the Arduino USB cable connected and keep the laptop on
battery with its charger and mains-powered peripherals unplugged. Peel the backing off
the two pads on Patchy and place them over the forearm muscle. Peel the backing off the
separate reference pad and place it on the bony part of your elbow as shown in Step 4.

Using Chords Web
----------------

For quick real-time visualization right from your browser, open
`Chords Web <https://chords.upsidedownlabs.tech/>`__. Close any Arduino Serial Monitor or
Serial Plotter window using the port. In Chords Web, click **Visualize Now**, then **Serial**.
Select the Arduino's port and click **Connect**. With ``OUT`` wired to ``A0``, look at **Channel 1**.

.. figure:: ../../../software/chords/chords-web/media/chords_emg_signal.*
    :align: center
    :alt: Visualizing EMG signals on Chords Web

    Visualizing EMG signals on Chords Web

Now flex your arm to visualize the muscle signals in real-time on your laptop.

Try making a fist and then relaxing your hand. Watch how the trace changes as the muscles in your
forearm tighten and relax.

Using Arduino legacy v1.8.19
----------------------------

To visualize the signal on Arduino v1.8.19, use the built-in Serial Plotter.

- If needed, select your board under ``Tools`` > ``Board`` and the same serial port you used
  for upload under ``Tools`` > ``Port``.
- Open the Serial Plotter (``Tools`` > ``Serial Plotter`` or ``Ctrl+Shift+L``) to visualize the EMG signals.
- Once the Serial Plotter is open, ensure the baud rate is set to ``115200``.
- Now flex your arm to visualize the muscle signals in real time on your laptop.

.. figure:: media/patchy-emg.*
    :align: center
    :alt: Forearm recording setup with Patchy, an Arduino Uno, and the EMG trace on a laptop.

    Visualizing EMG signals on Arduino IDE v1.8.x

Video Tutorial
===============

If you prefer a visual walkthrough, check out our video tutorial:

.. youtube:: 4dnCX3U7LS8
    :align: center
    :width: 100%
