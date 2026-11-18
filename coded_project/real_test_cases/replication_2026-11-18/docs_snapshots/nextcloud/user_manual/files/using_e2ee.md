# Using end-to-end encryption

If enabled server side, Nextcloud provides the possibility to encrypt your files on your devices. This is called end-to-end encryption, or E2EE, because the files are encrypted on your device and only decrypted on your device. The server never sees the unencrypted files, further protecting user privacy and data security.

## Enabling E2EE

If your administrator enabled the \[End-to-End Encryption app\](<https://apps.nextcloud.com/apps/end_to_end_encryption>), you can start using it from one of your devices. Open the settings of the Nextcloud client and look for the EE2E encryption settings.

<details>
<summary>Desktop</summary>

<img src="../images/e2ee-desktop-setup.png" width="750" alt="Setup E2EE on the desktop client" />

</details>

<details>
<summary>Android</summary>

<img src="../images/e2ee-android-setup.png" width="400" alt="Setup E2EE on Android" />

</details>

<details>
<summary>iOS</summary>

<img src="../images/e2ee-ios-setup-1.png" width="400" alt="Setup E2EE on iOS step 1" />

<img src="../images/e2ee-ios-setup-2.png" width="400" alt="Setup E2EE on iOS step 2" />

<img src="../images/e2ee-ios-setup-3.png" width="400" alt="Setup E2EE on iOS step 3" />

</details>

<details>
<summary>Web</summary>

> [!WARNING]
> It is not possible to enable encryption on a folder in the browser. This must be done on a client app, either a desktop or mobile client.

</details>

<br />

## Encrypting a folder

> [!WARNING]
> You can only enable encryption on empty folders.

<details>
<summary>Desktop</summary>

<img src="../images/e2ee-desktop-encrypt-1.png" width="750" alt="Encrypting a folder on the desktop client step 1" />

<img src="../images/e2ee-desktop-encrypt-2.png" width="750" alt="Encrypting a folder on the desktop client step 2" />

<img src="../images/e2ee-desktop-encrypt-3.png" width="750" alt="Encrypting a folder on the desktop client step 3" />

</details>

<details>
<summary>Android</summary>

<img src="../images/e2ee-android-encrypt.png" width="400" alt="Encrypting a folder on an Android device" />

</details>

<details>
<summary>iOS</summary>

<img src="../images/e2ee-ios-encrypt.png" width="400" alt="Encrypting a folder on an iOS device" />

</details>

<details>
<summary>Web</summary>

> [!WARNING]
> It is not possible to enable encryption on a folder in the browser. This must be done on a client app, either a desktop or mobile client.

</details>

<br />

## Adding an E2EE device

<details>
<summary>Desktop</summary>

<img src="../images/e2ee-desktop-add.png" width="750" alt="Setup a new desktop client" />

</details>

<details>
<summary>Android</summary>

<img src="../images/e2ee-android-add.png" width="400" alt="Setup a new Android device" />

</details>

<details>
<summary>iOS</summary>

<img src="../images/e2ee-ios-add.png" width="400" alt="Setup a new iOS device" />

</details>

<details>
<summary>Web</summary>

In the browser, first enable E2EE in the personal settings. This is needed, as E2EE is less secure in the browser, requiring you to fully trust the administrator to not alter the source code the browser will execute. E2EE folders are currently read-only. Therefore, it is not possible to add, remove, edit, or share an E2EE file from the browser.

<img src="../images/e2ee-web-add-1.png" width="750" alt="Setup a new browser session step 1" />

<img src="../images/e2ee-web-add-2.png" width="750" alt="Setup a new browser session step 2" />

<img src="../images/e2ee-web-add-3.png" width="750" alt="Setup a new browser session step 3" />

</details>

<br />

## Displaying the mnemonic

The mnemonic is a list of words that is used to encrypt and decrypt your files. It is important to keep this mnemonic safe, as it is the only way to access your files if you lose access to your device. If you lose access to your mnemonic, you will lose access to your files.

<details>
<summary>Desktop</summary>

<img src="../images/e2ee-desktop-mnemonic.png" width="750" alt="Displaying the mnemonic on the desktop client" />

</details>

<details>
<summary>Android</summary>

<img src="../images/e2ee-android-mnemonic.png" width="400" alt="Displaying the mnemonic on an Android device" />

</details>

<details>
<summary>iOS</summary>

<img src="../images/e2ee-ios-mnemonic.png" width="400" alt="Displaying the mnemonic on an iOS device" />

</details>

<details>
<summary>Web</summary>

> [!WARNING]
> It is not possible to display the mnemonic in the browser.

</details>

<br />
